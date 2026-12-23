#include "pqc_timer.h"
#include "main.h"
#include <stdio.h>

/* 1 μs ανά tick. Το UIF καταγράφει μία υπερχείλιση ανά μέτρηση. */
#define TIM2_TICK_HZ 1000000U
#define MAX_SKEW_US 10U

static bool elapsed_cycles(const pqc_timer_t *timer, uint32_t hz, uint64_t *cycles);
static void print_u64(uint64_t value);

bool pqc_timer_init(void)
{
    SystemCoreClockUpdate();
    /* Στην παρούσα ρύθμιση APB1 /1 το ρολόι του TIM2 είναι το PCLK1. */
    uint32_t pclk = HAL_RCC_GetPCLK1Freq();
    if (__HAL_RCC_TIM2_IS_CLK_ENABLED() || (RCC->D2CFGR & RCC_D2CFGR_D2PPRE1) != 0U ||
        pclk < TIM2_TICK_HZ || pclk % TIM2_TICK_HZ != 0U ||
        pclk / TIM2_TICK_HZ - 1U > TIM_PSC_PSC_Msk || SystemCoreClock == 0U)
    {
        printf("TIM2 busy or unsupported clock configuration\r\n");
        return false;
    }

    CoreDebug->DEMCR |= CoreDebug_DEMCR_TRCENA_Msk;
    DWT->LAR = 0xC5ACCE55UL;
    DWT->CTRL |= DWT_CTRL_CYCCNTENA_Msk;
    __DSB();
    __ISB();

    /* Έλεγχος του DWT χωρίς μηδενισμό του κοινού μετρητή. */
    uint32_t before = DWT->CYCCNT;
    __NOP();
    __NOP();
    __NOP();
    if (DWT->CYCCNT == before)
    {
        printf("DWT cycle counter stopped\r\n");
        return false;
    }

    /* Αποκλειστική χρήση του TIM2 χωρίς διακοπές ή εξάρτηση από το SysTick. */
    __HAL_RCC_TIM2_CLK_ENABLE();
    __HAL_RCC_TIM2_FORCE_RESET();
    __HAL_RCC_TIM2_RELEASE_RESET();

    /* Επιβεβαιώνουμε την έξοδο από reset πριν γράψουμε στον TIM2.
       Δεν βασιζόμαστε στην καθυστέρηση που έδινε ο κώδικας με -O0. */
    if ((RCC->APB1LRSTR & RCC_APB1LRSTR_TIM2RST) != 0U)
    {
        printf("TIM2 reset FAILED\r\n");
        return false;
    }
    __DSB();
    TIM2->CR1 = 0U;
    TIM2->SR = 0U;
    TIM2->ARR = UINT32_MAX;

    /* Στα 64 MHz θέλουμε PSC=63, δηλαδή έναν παλμό ανά μs. */
    const uint32_t prescaler = pclk / TIM2_TICK_HZ - 1U;
    TIM2->PSC = prescaler;
    const uint32_t actual = TIM2->PSC;
    if (actual != prescaler)
    {
        printf("TIM2 PSC FAILED: expected=%lu read=%lu\r\n",
               (unsigned long)prescaler, (unsigned long)actual);
        return false;
    }

    /* Η ανάγνωση του PSC επιβεβαιώνει μόνο την εγγραφή. Το UG φορτώνει
       τον διαιρέτη και το UIF επιβεβαιώνει ότι έγινε η ενημέρωση. */
    TIM2->EGR = TIM_EGR_UG;
    for (uint32_t polls = 0; (TIM2->SR & TIM_SR_UIF) == 0U; ++polls)
    {
        if (polls >= 1000U)
        {
            printf("TIM2 update FAILED: UIF timeout\r\n");
            return false;
        }
    }
    TIM2->SR = 0U; /* Το αρχικό UIF δεν είναι υπερχείλιση της μέτρησης. */

    /* Σύντομος έλεγχος πριν από τις πράξεις, χωρίς HAL_Delay ή αναμονή IRQ. */
    pqc_timer_t probe;
    uint32_t hal_start = HAL_GetTick();
    pqc_timer_start(&probe);
    uint32_t target = SystemCoreClock / 200U; /* 5 ms */
    for (uint32_t i = 0; i < target && DWT->CYCCNT - probe.cycles < target; ++i)
    {
        __NOP();
    }
    pqc_timer_stop(&probe);
    uint32_t hal_ms = HAL_GetTick() - hal_start;
    printf("Timer check: DWT=%lu cycles, TIM2=", (unsigned long)probe.cycles);
    print_u64(probe.tim2_us);
    printf(" us, HAL=%lu ms\r\n", (unsigned long)hal_ms);
    if (hal_ms == 0U)
    {
        printf("HAL tick stalled: PRIMASK=%lu BASEPRI=%lu FAULTMASK=%lu "
               "SysTick CTRL=0x%lx LOAD=%lu VTOR=0x%lx\r\n",
               (unsigned long)__get_PRIMASK(), (unsigned long)__get_BASEPRI(),
               (unsigned long)__get_FAULTMASK(), (unsigned long)SysTick->CTRL,
               (unsigned long)SysTick->LOAD, (unsigned long)SCB->VTOR);
    }
    uint64_t checked;
    return probe.cycles >= target && probe.tim2_us != 0U && probe.tim2_us <= UINT32_MAX &&
           elapsed_cycles(&probe, SystemCoreClock, &checked);
}

void pqc_timer_start(pqc_timer_t *timer)
{
    /* Ο TIM2 είναι σταματημένος. Καθαρίζουμε και το UIF από το αρχικό UG. */
    TIM2->CNT = 0U;
    TIM2->SR = 0U;
    TIM2->CR1 = TIM_CR1_CEN;
    __DSB();
    __ISB();
    timer->cycles = DWT->CYCCNT;
}

void pqc_timer_stop(pqc_timer_t *timer)
{
    __DSB();
    __ISB();
    uint32_t end_cycles = DWT->CYCCNT;
    /* Παγώνουμε τον TIM2 πριν διαβάσουμε CNT και UIF για το ίδιο στιγμιότυπο. */
    TIM2->CR1 = 0U;
    timer->tim2_us = TIM2->CNT;
    if ((TIM2->SR & TIM_SR_UIF) != 0U)
    {
        timer->tim2_us += UINT64_C(1) << 32;
    }
    timer->cycles = end_cycles - timer->cycles;
}

/*
 * Η διαφορά του DWT δίνει τα χαμηλά 32 bit. Επιλέγουμε το πλήθος
 * ολόκληρων περιόδων που συμφωνεί καλύτερα με το διάστημα του TIM2.
 */
static bool elapsed_cycles(const pqc_timer_t *timer, uint32_t hz, uint64_t *cycles)
{
    const uint64_t period = UINT64_C(1) << 32;
    uint64_t expected = timer->tim2_us * hz / TIM2_TICK_HZ;
    uint64_t total = timer->cycles;
    if (expected > total)
    {
        uint64_t periods = (expected - total + period / 2U) / period;
        total += periods * period;
    }

    /* Περιθώριο για διαδοχικές αναγνώσεις και κβαντισμό του TIM2. */
    uint64_t error = total > expected ? total - expected : expected - total;
    if (hz == 0U || error > (uint64_t)hz * MAX_SKEW_US / TIM2_TICK_HZ)
    {
        return false;
    }
    *cycles = total;
    return true;
}

/* Το nano.specs δεν εγγυάται υποστήριξη του %llu από την printf. */
static void print_u64(uint64_t value)
{
    char digits[21];
    char *p = digits + sizeof(digits);
    *--p = '\0';
    do
    {
        *--p = (char)('0' + value % 10U);
        value /= 10U;
    } while (value != 0U);
    printf("%s", p);
}

void pqc_timer_print_header(void)
{
    printf("CSV,Algorithm,Operation,Iteration,DWT_Raw_Cycles,TIM2_us,Wraps,"
           "Total_Cycles,Time_ms,Core_Hz,Status\r\n");
}

void pqc_timer_print(const char *algorithm, const char *operation,
                     uint32_t iteration, const pqc_timer_t *timer)
{
    uint32_t hz = SystemCoreClock;
    uint64_t cycles;
    printf("CSV,%s,%s,%lu,%lu,", algorithm, operation, (unsigned long)iteration,
           (unsigned long)timer->cycles);
    print_u64(timer->tim2_us);
    if (!elapsed_cycles(timer, hz, &cycles))
    {
        printf(",,,,%lu,INVALID\r\n", (unsigned long)hz);
        printf("%s: timing INVALID\r\n", operation);
        return;
    }

    /* Χωριστή μετατροπή ολόκληρων δευτερολέπτων για αποφυγή υπερχείλισης. */
    uint64_t us = (cycles / hz) * 1000000U + (cycles % hz) * 1000000U / hz;
    unsigned long wraps = (unsigned long)(cycles >> 32);
    printf(",%lu,", wraps);
    print_u64(cycles);
    printf(",%lu.%03lu,%lu,OK\r\n", (unsigned long)(us / 1000U),
           (unsigned long)(us % 1000U), (unsigned long)hz);

    printf("%s: ", operation);
    print_u64(cycles);
    printf(" cycles, ");
    print_u64(us);
    printf(" us (TIM2=");
    print_u64(timer->tim2_us);
    printf(" us, wraps=%lu)\r\n", wraps);
}

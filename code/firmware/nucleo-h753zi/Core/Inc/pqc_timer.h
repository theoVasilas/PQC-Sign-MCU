#ifndef PQC_TIMER_H
#define PQC_TIMER_H

#include <stdbool.h>
#include <stdint.h>

/* Μετά το stop: διαφορά DWT modulo 2^32 και χρόνος TIM2 σε μs. */
typedef struct
{
    uint32_t cycles;
    uint64_t tim2_us;
} pqc_timer_t;

/* Αρχικοποίηση μία φορά, με αποκλειστική χρήση του TIM2 από το benchmark. */
bool pqc_timer_init(void);
/* Μία πράξη κάθε φορά, διάρκειας μικρότερης από 2^33 μs. */
void pqc_timer_start(pqc_timer_t *timer);
void pqc_timer_stop(pqc_timer_t *timer);
void pqc_timer_print_header(void);
void pqc_timer_print(const char *algorithm, const char *operation,
                     uint32_t iteration, const pqc_timer_t *timer);

#endif

#include <stdio.h>

#include "main.h"
#include "api.h"
#include "pqc_test.h"

/*
 * Λειτουργική δοκιμή της ML-DSA-44:
 * 1. Δημιουργεί ένα ζεύγος δημόσιου και μυστικού κλειδιού.
 * 2. Υπογράφει ένα δοκιμαστικό μήνυμα με το μυστικό κλειδί.
 * 3. Επαληθεύει την υπογραφή με το δημόσιο κλειδί.
 * 4. Αλλοιώνει την υπογραφή και ελέγχει ότι απορρίπτεται.
 *
 * Η δοκιμή εμφανίζει τα αποτελέσματα στη σειριακή θύρα.
 * Μετρά τους κύκλους και τον χρόνο δημιουργίας κλειδιών.
 */

/* ---------- Signature test ---------- */

void pqc_test(void)
{
    static uint8_t public_key[PQCLEAN_MLDSA44_CLEAN_CRYPTO_PUBLICKEYBYTES];
    static uint8_t secret_key[PQCLEAN_MLDSA44_CLEAN_CRYPTO_SECRETKEYBYTES];
    static uint8_t signature[PQCLEAN_MLDSA44_CLEAN_CRYPTO_BYTES];

    const uint8_t message[] = "Hello from STM32!";
    size_t signature_length = 0;
    int result;
    uint32_t start_cycles;
    uint32_t keygen_cycles;
    uint32_t keygen_us;

    /* Ενημέρωση της συχνότητας πυρήνα για τη μετατροπή κύκλων σε χρόνο. */
    SystemCoreClockUpdate();

    /* Ενεργοποίηση του DWT και ξεκλείδωμα των καταχωρητών του Cortex-M7. */
    CoreDebug->DEMCR |= CoreDebug_DEMCR_TRCENA_Msk;
    DWT->LAR = 0xC5ACCE55UL;
    DWT->CYCCNT = 0;
    DWT->CTRL |= DWT_CTRL_CYCCNTENA_Msk;
    __DSB();
    __ISB();

    /* Έλεγχος ότι ο μετρητής προχωρά */
    start_cycles = DWT->CYCCNT;
    __NOP();
    __NOP();
    __NOP();
    if (DWT->CYCCNT == start_cycles)
    {
        printf("DWT cycle counter FAILED\r\n");
        return;
    }

    printf("Core clock: %lu Hz\r\n", (unsigned long)SystemCoreClock);

    printf("ML-DSA-44: key generation...\r\n");

    /* Generate a key pair -----------------------------------------------*/
    
    /* Χρονομέτρηση μόνο της keygen, μαζί με το hardware RNG που καλεί. */
    __DSB();
    __ISB();
    start_cycles = DWT->CYCCNT;
    result = PQCLEAN_MLDSA44_CLEAN_crypto_sign_keypair( public_key, secret_key);
    __DSB();
    __ISB();
    keygen_cycles = DWT->CYCCNT - start_cycles;

    keygen_us = (uint32_t)(((uint64_t)keygen_cycles * 1000000ULL) / SystemCoreClock);

    if (result != 0)    {
        printf("Key generation FAILED\r\n");
        return;
    }

    printf("Key generation OK\r\n");
    printf("Keygen: %lu cycles, %lu us\r\n", (unsigned long)keygen_cycles, (unsigned long)keygen_us);
    printf("Signing...\r\n");

    result = PQCLEAN_MLDSA44_CLEAN_crypto_sign_signature(
        signature, 
        &signature_length,
        message, 
        sizeof(message) - 1, 
        secret_key);

    if (result != 0)
    {
        printf("Signing FAILED\r\n");
        return;
    }

    printf("Signing OK: %lu bytes\r\n", (unsigned long)signature_length);

    /* Verify the signature --------------------------------------------*/

    result = PQCLEAN_MLDSA44_CLEAN_crypto_sign_verify(
        signature, 
        signature_length,
        message, 
        sizeof(message) - 1, 
        public_key);

    if (result != 0)
    {
        printf("Verification FAILED\r\n");
        return;
    }

    printf("Verification OK\r\n");

    /* A modified signature must be rejected. --------------------------*/
    signature[0] ^= 1;

    result = PQCLEAN_MLDSA44_CLEAN_crypto_sign_verify(
        signature, 
        signature_length,
        message, 
        sizeof(message) - 1, 
        public_key);

    printf("Modified signature rejected: %s\r\n",  result != 0 ? "OK" : "FAILED");
}
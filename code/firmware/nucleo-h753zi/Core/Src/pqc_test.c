#include <stdio.h>

#include "main.h"
#include "signature_api.h"
#include "pqc_test.h"
#include "pqc_timer.h"

/*
 * Λειτουργική δοκιμή του σχήματος που επιλέχθηκε στο CMake:
 * 1. Δημιουργεί ένα ζεύγος δημόσιου και μυστικού κλειδιού.
 * 2. Υπογράφει ένα δοκιμαστικό μήνυμα με το μυστικό κλειδί.
 * 3. Επαληθεύει την υπογραφή με το δημόσιο κλειδί.
 * 4. Αλλοιώνει την υπογραφή και ελέγχει ότι απορρίπτεται.
 *
 * Η δοκιμή εμφανίζει τα αποτελέσματα στη σειριακή θύρα.
 * Μετρά χωριστά την παραγωγή κλειδιών, την υπογραφή και την επαλήθευση.
 */

/* ---------- Signature test ---------- */

void pqc_test(void)
{
    static uint8_t public_key[TEST_PUBLICKEY_BYTES];
    static uint8_t secret_key[TEST_SECRETKEY_BYTES];
    static uint8_t signature[TEST_SIGNATURE_BYTES];

    const uint8_t message[] = "Hello from STM32!";
    size_t signature_length = 0;
    int result;
    pqc_timer_t timer;
    if (!pqc_timer_init()){printf("DWT/TIM2 check FAILED\r\n");return;}

    printf("Core clock: %lu Hz\r\n", (unsigned long)SystemCoreClock);
    pqc_timer_print_header();

    /* Generate a key pair -----------------------------------------------*/
    /* Περιλαμβάνεται ο χρόνος του hardware RNG που καλεί η keygen. */
    printf("%s: key generation...\r\n", TEST_NAME);
    pqc_timer_start(&timer);

    result = test_keypair( public_key, secret_key);

    pqc_timer_stop(&timer);

    if (result != 0){printf("Key generation FAILED\r\n");return;}

    printf("Key generation OK\r\n");
    pqc_timer_print(TEST_NAME, "Keygen", 1U, &timer);

    /* Sign a message --------------------------------------------------*/
    printf("Signing...\r\n");
    pqc_timer_start(&timer);

    result = test_sign(
        signature, 
        &signature_length,
        message, 
        sizeof(message) - 1, 
        secret_key);

    pqc_timer_stop(&timer);

    if (result != 0){printf("Signing FAILED\r\n");return;}

    printf("Signing OK: %lu bytes\r\n", (unsigned long)signature_length);
    pqc_timer_print(TEST_NAME, "Sign", 1U, &timer);

    /* Verify the signature --------------------------------------------*/
    printf("Verifying...\r\n");
    pqc_timer_start(&timer);

    result = test_verify(
        signature, 
        signature_length,
        message, 
        sizeof(message) - 1, 
        public_key);

    pqc_timer_stop(&timer);

    if (result != 0){printf("Verification FAILED\r\n");return;}

    printf("Verification OK\r\n");
    pqc_timer_print(TEST_NAME, "Verify", 1U, &timer);

    /* A modified signature must be rejected. --------------------------*/
    signature[0] ^= 1;
    result = test_verify(
        signature, 
        signature_length,
        message, 
        sizeof(message) - 1, 
        public_key);
    printf("Modified signature rejected: %s\r\n",  result != 0 ? "OK" : "FAILED");
}

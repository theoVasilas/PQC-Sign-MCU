#ifndef BENCH_FNDSA_API_H
#define BENCH_FNDSA_API_H

#include <stdint.h>
#include "fndsa.h"

#define TEST_PUBLICKEY_BYTES FNDSA_VRFY_KEY_SIZE(TEST_LOGN)
#define TEST_SECRETKEY_BYTES FNDSA_SIGN_KEY_SIZE(TEST_LOGN)
#define TEST_SIGNATURE_BYTES FNDSA_SIGNATURE_SIZE(TEST_LOGN)

static inline int test_keypair(uint8_t *pk, uint8_t *sk)
{
    /* Πρώτο το signing key, δεύτερο το verification key. */
    return fndsa_keygen(TEST_LOGN, sk, pk) == 1 ? 0 : -1;
}

static inline int test_sign(uint8_t *sig, size_t *len, const uint8_t *msg,
                            size_t size, const uint8_t *sk)
{
    /* Αρχικό μήνυμα, χωρίς prehash, με κενό context. */
    *len = fndsa_sign(sk, TEST_SECRETKEY_BYTES, NULL, 0, FNDSA_HASH_ID_RAW,
                      msg, size, sig, TEST_SIGNATURE_BYTES);
    return *len == TEST_SIGNATURE_BYTES ? 0 : -1;
}

static inline int test_verify(const uint8_t *sig, size_t len, const uint8_t *msg,
                              size_t size, const uint8_t *pk)
{
    return fndsa_verify(sig, len, pk, TEST_PUBLICKEY_BYTES, NULL, 0,
                        FNDSA_HASH_ID_RAW, msg, size) == 1 ? 0 : -1;
}
#endif

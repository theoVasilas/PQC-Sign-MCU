#ifndef BENCH_MLDSA_NATIVE_API_H
#define BENCH_MLDSA_NATIVE_API_H

#include <stddef.h>
#include <stdint.h>
#include "mldsa_native.h"

#define TEST_PUBLICKEY_BYTES MLDSA_PUBLICKEYBYTES(MLD_CONFIG_PARAMETER_SET)
#define TEST_SECRETKEY_BYTES MLDSA_SECRETKEYBYTES(MLD_CONFIG_PARAMETER_SET)
#define TEST_SIGNATURE_BYTES MLDSA_BYTES(MLD_CONFIG_PARAMETER_SET)
#define test_keypair bench_mldsa_keypair

/* Υπογραφή του αρχικού μηνύματος με κενό context και τυχαιότητα από το RNG. */
static inline int test_sign(uint8_t *sig, size_t *len, const uint8_t *msg,
                            size_t size, const uint8_t *sk)
{
    int rc = bench_mldsa_signature(sig, msg, size, NULL, 0, sk);
    *len = rc == 0 ? TEST_SIGNATURE_BYTES : 0;
    return rc;
}

static inline int test_verify(const uint8_t *sig, size_t len, const uint8_t *msg,
                              size_t size, const uint8_t *pk)
{
    /* Το API της βιβλιοθήκης δέχεται μόνο υπογραφές σταθερού μήκους. */
    if (len != TEST_SIGNATURE_BYTES) return -1;
    return bench_mldsa_verify(sig, msg, size, NULL, 0, pk);
}
#endif

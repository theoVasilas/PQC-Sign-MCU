#ifndef BENCH_SLHDSA_API_H
#define BENCH_SLHDSA_API_H

#include <stddef.h>
#include <stdint.h>
#include "slh_dsa.h"

#define TEST_PUBLICKEY_BYTES (2 * TEST_SLH_N)
#define TEST_SECRETKEY_BYTES (4 * TEST_SLH_N)

int randombytes(uint8_t *output, size_t n);

static inline int test_keypair(uint8_t *pk, uint8_t *sk)
{
    /* Το slh_keygen δέχεται πρώτο το ιδιωτικό κλειδί. */
    const slh_param_t *p = &TEST_SLH_PARAMS;
    if (slh_pk_sz(p) != TEST_PUBLICKEY_BYTES || slh_sk_sz(p) != TEST_SECRETKEY_BYTES ||
        slh_sig_sz(p) != TEST_SIGNATURE_BYTES) return -1;
    return slh_keygen(sk, pk, randombytes, p);
}

static inline int test_sign(uint8_t *sig, size_t *len, const uint8_t *msg,
                            size_t size, const uint8_t *sk)
{
    /* Pure SLH-DSA, κενό context. Το κόστος του RNG μετράει στην υπογραφή. */
    uint8_t rnd[TEST_SLH_N];
    if (randombytes(rnd, sizeof rnd) != 0) return -1;
    *len = slh_sign(sig, msg, size, (const uint8_t *)"", 0, sk, rnd, &TEST_SLH_PARAMS);
    return *len == TEST_SIGNATURE_BYTES ? 0 : -1;
}

static inline int test_verify(const uint8_t *sig, size_t len, const uint8_t *msg,
                              size_t size, const uint8_t *pk)
{
    /* Η βιβλιοθήκη επιστρέφει 1 στην επιτυχία, το κοινό τεστ περιμένει 0. */
    return slh_verify(msg, size, sig, len, (const uint8_t *)"", 0, pk, &TEST_SLH_PARAMS) == 1
           ? 0 : -1;
}
#endif

/* Windows host measurement backend and benchmark statistics. */
#ifndef _WIN32
#error "This benchmark uses Windows QueryPerformanceCounter; build with MinGW-w64."
#endif

#define WIN32_LEAN_AND_MEAN
#include <windows.h>
#include <stdio.h>
#include <stdlib.h>

#include "benchmarks.h"
#include "signature_api.h"

static uint8_t public_key[TEST_PUBLICKEY_BYTES];
static uint8_t secret_key[TEST_SECRETKEY_BYTES];
static uint8_t signature[TEST_SIGNATURE_BYTES];
static double ticks_per_us;

static LONGLONG timestamp(void)
{
    LARGE_INTEGER counter;
    if (!QueryPerformanceCounter(&counter)) { //Windows high-resolution performance counter
        fputs("FAIL: QueryPerformanceCounter\n", stderr);
        exit(EXIT_FAILURE);
    }
    return counter.QuadPart;
}

int benchmark_init(int64_t *frequency_hz)
{
    LARGE_INTEGER frequency;
    if (!QueryPerformanceFrequency(&frequency) || frequency.QuadPart <= 0) {
        fputs("FAIL: QueryPerformanceFrequency\n", stderr);
        return 0;
    }
    ticks_per_us = (double)frequency.QuadPart / 1000000.0;
    *frequency_hz = (int64_t)frequency.QuadPart;
    return 1;
}

int benchmark_measure(const uint8_t *message, size_t message_bytes, benchmark_sample *out)
{
    LONGLONG start, end;
    int status;
    size_t signature_bytes = 0;

    /* Each iteration signs with a fresh key and verifies its new signature.
     * Return checks and all output are outside the timed intervals.
     * Platform randomness requested inside PQClean is included in latency. */
    start = timestamp();
    status = test_keypair(public_key, secret_key);
    end = timestamp();
    if (status != 0) {
        fputs("FAIL: key generation\n", stderr);
        return 0;
    }
    out->keygen_us = (double)(end - start) / ticks_per_us;

    start = timestamp();
    status = test_sign(signature, &signature_bytes, message, message_bytes,
                       secret_key);
    end = timestamp();
    if (status != 0 || signature_bytes == 0 || signature_bytes > sizeof signature) {
        fputs("FAIL: signing or invalid signature length\n", stderr);
        return 0;
    }
    out->sign_us = (double)(end - start) / ticks_per_us;
    out->signature_bytes = signature_bytes;

    start = timestamp();
    status = test_verify(signature, signature_bytes, message, message_bytes,
                         public_key);
    end = timestamp();
    if (status != 0) {
        fputs("FAIL: valid signature rejected\n", stderr);
        return 0;
    }
    out->verify_us = (double)(end - start) / ticks_per_us;
    return 1;
}

static int compare_double(const void *left, const void *right)
{
    double a = *(const double *)left;
    double b = *(const double *)right;
    return (a > b) - (a < b);
}

void benchmark_summarize(const char *operation, double *values, size_t count)
{
    double total = 0;
    for (size_t i = 0; i < count; ++i) {
        total += values[i];
    }

    qsort(values, count, sizeof *values, compare_double);

    double median = count % 2 ? values[count / 2]
        : (values[count / 2 - 1] + values[count / 2]) / 2;

    fprintf(stderr, "%-8s %12.3f %12.3f %12.3f %12.3f\n", operation,
            values[0], median, total / (double)count, values[count - 1]);
}

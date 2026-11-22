#ifndef TEST_BENCHMARKS_H
#define TEST_BENCHMARKS_H

#include <stddef.h>
#include <stdint.h>
#include <stdio.h>

/* Latencies in microseconds and actual signature length for one iteration. */
typedef struct {
    double keygen_us;
    double sign_us;
    double verify_us;
    size_t signature_bytes;
} benchmark_sample;


/* Initialize the Windows timer before measuring; return 1 on success, 0 on failure. */
int benchmark_init(int64_t *frequency_hz);


/* Generate a fresh key, sign, and verify; return 1 on success, 0 on failure. */
int benchmark_measure(const uint8_t *message, size_t message_bytes,
                      benchmark_sample *sample);


/* Create a new dated CSV under results/host/<algorithm>; never overwrite a run. */
FILE *benchmark_open_csv(void);

#endif

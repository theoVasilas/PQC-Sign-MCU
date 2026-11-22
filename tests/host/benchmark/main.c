/* Fixed Windows host benchmark: four payload sizes, one timestamped CSV per run. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#include "benchmarks.h"
#include "signature_api.h"

#define STRINGIFY_INNER(x) #x
#define STRINGIFY(x) STRINGIFY_INNER(x)


int main(void)
{
    /* ---------- Configuration ---------- */
    enum { ITERATIONS = 100, WARMUP = 3 };
    static const size_t payloads[] = {32, 128, 256, 512};
    static uint8_t message[512];
    static benchmark_sample samples[4][ITERATIONS];
    const size_t payload_count = 4;
    int64_t frequency_hz;
    int result = EXIT_FAILURE;



    /* ---------- Initialization ---------- */
    if (!benchmark_init(&frequency_hz)) {
        return EXIT_FAILURE;
    }

    FILE *csv = benchmark_open_csv();

    if (!csv) {
        return EXIT_FAILURE;
    }

    /* Use the same deterministic message bytes for every run. */
    for (size_t byte_index = 0; byte_index < sizeof message; ++byte_index) {
        message[byte_index] = (uint8_t)byte_index;
    }

    fprintf(stderr, "%s: %d iterations per payload; warmup=%d; "
            "GCC %s; QPC=%lld Hz\n", STRINGIFY(TEST_PREFIX),
            ITERATIONS, WARMUP, __VERSION__, (long long)frequency_hz);



    /* ---------- Benchmarks ---------- */
    benchmark_sample discarded;

    for (size_t payload_index = 0; payload_index < payload_count; ++payload_index) {
        /* Warmup: discard these results. */
        for (size_t iteration = 0; iteration < WARMUP; ++iteration) {
            if (!benchmark_measure(message, payloads[payload_index], &discarded)) {
                goto done;
            }
        }



        /* Measurements: store the results for this payload. */
        for (size_t iteration = 0; iteration < ITERATIONS; ++iteration) {
            if (!benchmark_measure(message, payloads[payload_index],
                                   &samples[payload_index][iteration])) {
                goto done;
            }
        }
    }



    /* ---------- CSV output ---------- */
    /* Write after all measurements to avoid disk I/O between samples. */
    fputs("implementation,iteration,message_bytes,public_key_bytes,secret_key_bytes,"
          "signature_capacity_bytes,signature_bytes,keygen_us,sign_us,verify_us\n", csv);

    for (size_t payload_index = 0; payload_index < payload_count; ++payload_index) {
        for (size_t iteration = 0; iteration < ITERATIONS; ++iteration) {
            const benchmark_sample *sample = &samples[payload_index][iteration];

            fprintf(csv, "%s,%zu,%zu,%zu,%zu,%zu,%zu,%.3f,%.3f,%.3f\n",
                    STRINGIFY(TEST_PREFIX), iteration + 1, payloads[payload_index],
                    (size_t)TEST_PUBLICKEY_BYTES, (size_t)TEST_SECRETKEY_BYTES,
                    (size_t)TEST_SIGNATURE_BYTES, sample->signature_bytes,
                    sample->keygen_us, sample->sign_us, sample->verify_us);
        }
    }

    if (fflush(csv) != 0 || ferror(csv)) {
        fputs("FAIL: writing CSV\n", stderr);
        goto done;
    }

    result = EXIT_SUCCESS;



    /* ---------- Cleanup ---------- */
done:
    if (fclose(csv) != 0) {
        fputs("FAIL: closing CSV\n", stderr);
        result = EXIT_FAILURE;
    }

    return result;
}

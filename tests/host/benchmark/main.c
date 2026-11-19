//////////////////////////////////////////////////////
//        Read arguments
//              ↓
// Set up timer, memory, and message
//              ↓
//Run warmups and discard their results
//              ↓
//Repeatedly generate keys → sign → verify
//              ↓
// Write CSV and print statistics
//              ↓
//     Free memory and exit
/////////////////////////////////////////////////////
/* Windows host latency benchmark. stdout is CSV; stderr is the run summary. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "benchmarks.h"
#include "signature_api.h"

// macros for retrieving the implementation name from the build system. The build system
#define STRINGIFY_INNER(x) #x
#define STRINGIFY(x) STRINGIFY_INNER(x)

/* Parse bounded decimal integers, rejecting signs, whitespace and overflow. */
static int parse_number(const char *text, size_t maximum, size_t *result)
{
    size_t value = 0;
    if (*text == '\0') {
        return 0;
    }
    for (; *text; ++text) {
        if (*text < '0' || *text > '9') {
            return 0;
        }
        size_t digit = (size_t)(*text - '0');
        if (value > (maximum - digit) / 10) {
            return 0;
        }
        value = value * 10 + digit;
    }
    *result = value;
    return 1;
}

int main(int argc, char **argv)
{
    size_t iterations = 100, message_bytes = 32, warmup = 3;
    int64_t frequency_hz;
    FILE *csv = stdout;

    if (argc == 2 && strcmp(argv[1], "--help") == 0) {
        printf("Usage: %s [iterations [message_bytes [warmup [output.csv]]]]\n"
               "Defaults: 100 iterations, 32-byte message, 3 warmup runs.\n"
               "Limits: iterations 1..1000000, message 0..1048576 bytes, "
               "warmup 0..1000000.\n"
               "CSV goes to stdout or output.csv; summary goes to stderr.\n",
               argv[0]);
        return EXIT_SUCCESS;
    }
    if (argc > 5 ||
        (argc > 1 && !parse_number(argv[1], 1000000, &iterations)) ||
        iterations == 0 ||
        (argc > 2 && !parse_number(argv[2], 1048576, &message_bytes)) ||
        (argc > 3 && !parse_number(argv[3], 1000000, &warmup))) {
        fputs("Invalid arguments. Use --help for usage.\n", stderr);
        return EXIT_FAILURE;
    }
    if (!benchmark_init(&frequency_hz)) {
        return EXIT_FAILURE;
    }

    uint8_t *message = malloc(message_bytes ? message_bytes : 1);
    benchmark_sample *samples = calloc(iterations, sizeof *samples);
    double *values = malloc(iterations * sizeof *values);
    if (!message || !samples || !values) {
        fputs("FAIL: allocation\n", stderr);
        free(message);
        free(samples);
        free(values);
        return EXIT_FAILURE;
    }
    for (size_t i = 0; i < message_bytes; ++i) {
        message[i] = (uint8_t)i;
    }
    if (argc > 4) {
        csv = fopen(argv[4], "w");
        if (!csv) {
            perror("Cannot open CSV output");
            free(message);
            free(samples);
            free(values);
            return EXIT_FAILURE;
        }
    }

    fprintf(stderr, "%s Windows host benchmark; GCC %s; %zu-bit process\n"
            "Implementation: %s\n"
            "Iterations=%zu; message_bytes=%zu; warmup=%zu; QPC_Hz=%lld\n"
            "Public key=%zu bytes; secret key=%zu bytes; signature capacity=%zu bytes\n",
            TEST_NAME, __VERSION__, sizeof(void *) * 8, STRINGIFY(TEST_PREFIX),
            iterations, message_bytes, warmup, (long long)frequency_hz,
            (size_t)TEST_PUBLICKEY_BYTES, (size_t)TEST_SECRETKEY_BYTES, (size_t)TEST_SIGNATURE_BYTES);

    int result = EXIT_FAILURE;
    benchmark_sample discarded;
    fputs("Warming up...\n", stderr);
    for (size_t i = 0; i < warmup; ++i) {
        if (!benchmark_measure(message, message_bytes, &discarded)) {
            goto done;
        }
    }
    fputs("Measuring...\n", stderr);
    for (size_t i = 0; i < iterations; ++i) {
        if (!benchmark_measure(message, message_bytes, &samples[i])) {
            goto done;
        }
    }

    /* Write after all measurements to avoid disk/terminal I/O between samples. */
    fputs("implementation,iteration,message_bytes,public_key_bytes,secret_key_bytes,"
          "signature_capacity_bytes,signature_bytes,keygen_us,sign_us,verify_us\n", csv);
    for (size_t i = 0; i < iterations; ++i) {
        fprintf(csv, "%s,%zu,%zu,%zu,%zu,%zu,%zu,%.3f,%.3f,%.3f\n",
                STRINGIFY(TEST_PREFIX), i + 1, message_bytes,
                (size_t)TEST_PUBLICKEY_BYTES, (size_t)TEST_SECRETKEY_BYTES, (size_t)TEST_SIGNATURE_BYTES,
                samples[i].signature_bytes, samples[i].keygen_us,
                samples[i].sign_us, samples[i].verify_us);
    }
    if (fflush(csv) != 0 || ferror(csv)) {
        fputs("FAIL: writing CSV\n", stderr);
        goto done;
    }
    fprintf(stderr, "Times in microseconds (us); warmup excluded.\n"
            "%-8s %12s %12s %12s %12s\n", "Operation", "Min", "Median", "Mean", "Max");
    for (size_t i = 0; i < iterations; ++i) values[i] = samples[i].keygen_us;
    benchmark_summarize("keygen", values, iterations);
    for (size_t i = 0; i < iterations; ++i) values[i] = samples[i].sign_us;
    benchmark_summarize("sign", values, iterations);
    for (size_t i = 0; i < iterations; ++i) values[i] = samples[i].verify_us;
    benchmark_summarize("verify", values, iterations);
    result = EXIT_SUCCESS;

done: // in case of early exit, still free memory and close CSV

    if (csv != stdout && fclose(csv) != 0) {
        fputs("FAIL: closing CSV\n", stderr);
        result = EXIT_FAILURE;
    }

    free(message);
    free(samples);
    free(values);

    return result;
}

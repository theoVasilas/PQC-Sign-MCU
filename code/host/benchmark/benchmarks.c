/* Windows host measurements using QueryPerformanceCounter. */
#ifndef _WIN32
#error "This benchmark uses Windows QueryPerformanceCounter; build with MinGW-w64."
#endif

#define WIN32_LEAN_AND_MEAN
#include <windows.h>
#include <direct.h>
#include <errno.h>
#include <fcntl.h>
#include <io.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/stat.h>

#include "benchmarks.h"
#include "signature_api.h"

static uint8_t public_key[TEST_PUBLICKEY_BYTES];
static uint8_t secret_key[TEST_SECRETKEY_BYTES];
static uint8_t signature[TEST_SIGNATURE_BYTES];
static double ticks_per_us;


static LONGLONG timestamp(void)
{
    LARGE_INTEGER counter;

    if (!QueryPerformanceCounter(&counter)) {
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


int benchmark_measure(const uint8_t *message, size_t message_bytes,
                      benchmark_sample *sample)
{
    LONGLONG start_ticks;
    LONGLONG end_ticks;
    int status;
    size_t signature_bytes = 0;

    /* Time only the API calls, including their requests for randomness.
     * Keep result checks outside the timed intervals. */


    /* ---------- Key generation ---------- */
    start_ticks = timestamp();
    status = test_keypair(public_key, secret_key);
    end_ticks = timestamp();

    if (status != 0) {
        fputs("FAIL: key generation\n", stderr);
        return 0;
    }

    sample->keygen_us = (double)(end_ticks - start_ticks) / ticks_per_us;



    /* ---------- Signing ---------- */
    start_ticks = timestamp();
    status = test_sign(signature, &signature_bytes, message, message_bytes,
                       secret_key);
    end_ticks = timestamp();

    if (status != 0 || signature_bytes == 0 || signature_bytes > sizeof signature) {
        fputs("FAIL: signing or invalid signature length\n", stderr);
        return 0;
    }

    sample->sign_us = (double)(end_ticks - start_ticks) / ticks_per_us;
    sample->signature_bytes = signature_bytes;



    /* ---------- Verification ---------- */
    start_ticks = timestamp();
    status = test_verify(signature, signature_bytes, message, message_bytes,
                         public_key);
    end_ticks = timestamp();

    if (status != 0) {
        fputs("FAIL: valid signature rejected\n", stderr);
        return 0;
    }

    sample->verify_us = (double)(end_ticks - start_ticks) / ticks_per_us;

    return 1;
}


FILE *benchmark_open_csv(void)
{
    SYSTEMTIME current_time;
    char csv_path[256];
    const char *directories[] = {
        "results",
        "results/host",
        "results/host/" BENCH_ALGORITHM
    };
    const size_t directory_count = sizeof directories / sizeof directories[0];



    /* ---------- Results directories ---------- */
    for (size_t i = 0; i < directory_count; ++i) {
        if (_mkdir(directories[i]) != 0 && errno != EEXIST) {
            perror("Cannot create results directory");
            return NULL;
        }
    }



    /* ---------- Timestamped file ---------- */
    GetLocalTime(&current_time);

    for (unsigned int suffix = 0; ; ++suffix) {
        snprintf(csv_path, sizeof csv_path,
                 "results/host/%s/benchmark_%s_"
                 "%04d%02d%02d_%02d%02d%02d_%03d_%u.csv",
                 BENCH_ALGORITHM, BENCH_ALGORITHM,
                 current_time.wYear, current_time.wMonth, current_time.wDay,
                 current_time.wHour, current_time.wMinute, current_time.wSecond,
                 current_time.wMilliseconds, suffix);

        /* Exclusive creation preserves earlier runs if timestamps match. */
        int file_descriptor = _open(csv_path,
                                    _O_WRONLY | _O_CREAT | _O_EXCL | _O_TEXT,
                                    _S_IREAD | _S_IWRITE);

        if (file_descriptor < 0) {
            if (errno == EEXIST) {
                continue;
            }

            perror("Cannot create benchmark CSV");
            return NULL;
        }



        /* ---------- CSV stream ---------- */
        FILE *csv = _fdopen(file_descriptor, "w");

        if (!csv) {
            perror("Cannot open CSV stream");
            _close(file_descriptor);
            return NULL;
        }

        fprintf(stderr, "CSV: %s\n", csv_path);

        return csv;
    }
}

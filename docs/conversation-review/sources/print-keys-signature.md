# Print Keys and Signature

Ανάκτηση: 11/12/2026. Αναγνωριστικό συνομιλίας: `6a69f95a-ddd4-83ed-943b-7098b932ffa4`.

Ιστορική πηγή, όχι τρέχουσες οδηγίες ή επαληθευμένη βιβλιογραφία. Διατηρούνται τα διαθέσιμα κείμενα χρήστη/assistant σε χρονολογική σειρά. Εσωτερική συλλογιστική, tool logs και προσωπικό υλικό άλλων συνομιλιών δεν εξάγονται. Συνημμένα και ορισμένες παραπομπές μηνυμάτων δεν έχουν διαθέσιμο περιεχόμενο. Τα παραδείγματα εξόδου και οι προτάσεις assistant δεν είναι αποτελέσματα πειραμάτων.

## 2026-07-29T13:02:00.227Z — 6d086def-9c6c-4178-aa55-2905f39e22cb

### Χρήστης

i want to see 
public_key, secret_key, signature in my code 

#include <stdio.h>
#include <stdint.h>
#include <string.h>

#include "api.h"

int main(void)
{
    /* Allocate buffers using the sizes defined in api.h */
    uint8_t public_key[PQCLEAN_FALCON512_CLEAN_CRYPTO_PUBLICKEYBYTES];
    uint8_t secret_key[PQCLEAN_FALCON512_CLEAN_CRYPTO_SECRETKEYBYTES];

    uint8_t signature[PQCLEAN_FALCON512_CLEAN_CRYPTO_BYTES];
    size_t signature_len;

    const uint8_t message[] = "Hello Falcon-512!";
    size_t message_len = strlen((const char *)message);

    printf("=== Falcon-512 Test ===\n\n");

    /* Generate key pair */
    printf("Generating keypair...\n");

    if (PQCLEAN_FALCON512_CLEAN_crypto_sign_keypair(public_key, secret_key) != 0) {
        printf("Key generation FAILED\n");
        return 1;
    }

    printf("Key generation OK\n");
    printf("public_key: ", public_key ",secret_key : ", secret_key)

    /* Sign message */
    printf("Signing message...\n");

    if (PQCLEAN_FALCON512_CLEAN_crypto_sign_signature(
            signature,
            &signature_len,
            message,
            message_len,
            secret_key) != 0) {

        printf("Signing FAILED\n");
        return 1;
    }

    printf("Signing OK\n");
    printf("Signature length: %zu bytes\n", signature_len);

    /* Verify signature */
    printf("Verifying signature...\n");

    if (PQCLEAN_FALCON512_CLEAN_crypto_sign_verify(
            signature,
            signature_len,
            message,
            message_len,
            public_key) != 0) {

        printf("Verification FAILED\n");
        return 1;
    }

    printf("Verification SUCCESS\n");

    return 0;
}

### Assistant — ιστορική απάντηση

`public_key`, `secret_key`, and `signature` are **byte arrays** (`uint8_t[]`). They are **not strings**, so this line:

```c
printf("public_key: ", public_key ",secret_key : ", secret_key)
```

is not valid C, and even if it compiled it would not print the keys correctly.

The usual way is to print each byte in hexadecimal.

### Step 1. Add this helper function

```c
void print_hex(const char *label, const uint8_t *data, size_t len) {
    printf("%s (%zu bytes):\n", label, len);

    for (size_t i = 0; i < len; i++) {
        printf("%02X", data[i]);

        /* Print 16 bytes per line for readability */
        if ((i + 1) % 16 == 0)
            printf("\n");
        else
            printf(" ");
    }

    printf("\n\n");
}
```

---

### Step 2. Print the keys after key generation

Replace

```c
printf("Key generation OK\n");
printf("public_key: ", public_key ",secret_key : ", secret_key)
```

with

```c
printf("Key generation OK\n\n");

print_hex("Public Key",
          public_key,
          PQCLEAN_FALCON512_CLEAN_CRYPTO_PUBLICKEYBYTES);

print_hex("Secret Key",
          secret_key,
          PQCLEAN_FALCON512_CLEAN_CRYPTO_SECRETKEYBYTES);
```

---

### Step 3. Print the signature after signing

After

```c
printf("Signing OK\n");
printf("Signature length: %zu bytes\n", signature_len);
```

add

```c
print_hex("Signature", signature, signature_len);
```

---

### Your output will look similar to

```
=== Falcon-512 Test ===

Generating keypair...
Key generation OK

Public Key (897 bytes):
09 A3 4F C2 8B 7D ...
...
...

Secret Key (1281 bytes):
5A 93 C1 17 ...
...
...

Signing message...
Signing OK
Signature length: 666 bytes

Signature (666 bytes):
39 8F D2 77 ...
...
...

Verifying signature...
Verification SUCCESS
```

This is the standard way cryptographic libraries display binary data.

**Tip:** If you're using Falcon-512 from PQClean, the output can be quite long (public key ≈ 897 bytes, secret key ≈ 1281 bytes, signature up to 690+ bytes), so printing in hexadecimal is the correct approach for debugging.

## 2026-07-29T13:07:52.702Z — b1e10f11-3594-413f-b62c-f26d6d25396b

### Χρήστης

i put the void in a helper.c file .. i need to declere it right ?>

### Assistant — ιστορική απάντηση

Yes. If you moved `print_hex()` into `helper.c`, you need to declare it in a header file so that `main.c` knows it exists.

### helper.h

Create a file called `helper.h`:

```c
#ifndef HELPER_H
#define HELPER_H

#include <stddef.h>
#include <stdint.h>

void print_hex(const char *label, const uint8_t *data, size_t len);

#endif
```

### helper.c

```c
#include <stdio.h>
#include "helper.h"

void print_hex(const char *label, const uint8_t *data, size_t len) {
    printf("%s (%zu bytes):\n", label, len);

    for (size_t i = 0; i < len; i++) {
        printf("%02X", data[i]);

        if ((i + 1) % 16 == 0)
            printf("\n");
        else
            printf(" ");
    }

    printf("\n\n");
}
```

### main.c

Include the header:

```c
#include "helper.h"
```

Then you can simply call:

```c
print_hex("Public Key",
          public_key,
          PQCLEAN_FALCON512_CLEAN_CRYPTO_PUBLICKEYBYTES);

print_hex("Secret Key",
          secret_key,
          PQCLEAN_FALCON512_CLEAN_CRYPTO_SECRETKEYBYTES);

print_hex("Signature",
          signature,
          signature_len);
```

### Don't forget your Makefile

If `helper.c` is a separate source file, make sure it's compiled too.

For example:

```makefile
SRC = main.c \
      helper.c \
      ...
```

or, if you compile manually:

```bash
gcc main.c helper.c ... -o falcon_test -lm
```

Otherwise you'll get a linker error like:

```
undefined reference to `print_hex'
```

This is the standard C project organization:
- `helper.h` → declarations (function prototypes)
- `helper.c` → function implementations
- `main.c` → includes the header and calls the functions.

## 2026-07-31T11:55:10.014Z — e50853ed-a41a-4b63-aac0-c0eff0e8630e

### Χρήστης

the code is the same if i use 1024 falcon right ?

### Assistant — ιστορική απάντηση

Yes. The **program structure is exactly the same** for Falcon-1024. The only things that change are the **API names** and the **buffer sizes**.

For Falcon-512 you have:

```c
uint8_t public_key[PQCLEAN_FALCON512_CLEAN_CRYPTO_PUBLICKEYBYTES];
uint8_t secret_key[PQCLEAN_FALCON512_CLEAN_CRYPTO_SECRETKEYBYTES];
uint8_t signature[PQCLEAN_FALCON512_CLEAN_CRYPTO_BYTES];
```

For Falcon-1024 you simply change them to:

```c
uint8_t public_key[PQCLEAN_FALCON1024_CLEAN_CRYPTO_PUBLICKEYBYTES];
uint8_t secret_key[PQCLEAN_FALCON1024_CLEAN_CRYPTO_SECRETKEYBYTES];
uint8_t signature[PQCLEAN_FALCON1024_CLEAN_CRYPTO_BYTES];
```

And the function calls become:

```c
PQCLEAN_FALCON1024_CLEAN_crypto_sign_keypair(public_key, secret_key);

PQCLEAN_FALCON1024_CLEAN_crypto_sign_signature(
    signature,
    &signature_len,
    message,
    message_len,
    secret_key);

PQCLEAN_FALCON1024_CLEAN_crypto_sign_verify(
    signature,
    signature_len,
    message,
    message_len,
    public_key);
```

Your `print_hex()` helper **does not change at all** because it works for any `uint8_t` array and takes the length as an argument.

### In summary

The following parts stay **identical**:
- `main()` structure
- key generation flow
- signing flow
- verification flow
- `print_hex()`
- `helper.c` / `helper.h`

The only changes are:
- `PQCLEAN_FALCON512_CLEAN_...` → `PQCLEAN_FALCON1024_CLEAN_...`
- The constants such as `CRYPTO_PUBLICKEYBYTES`, `CRYPTO_SECRETKEYBYTES`, and `CRYPTO_BYTES` (their values are larger for Falcon-1024).

This is one of the design goals of the PQClean API: every parameter set exposes the same interface, making it easy to switch between Falcon-512 and Falcon-1024 by changing the algorithm-specific prefix.

## 2026-07-31T11:56:39.017Z — 69b24c0d-8768-4e0a-905f-7877cf21f81f

### Χρήστης

ok .... now help organise i have a folder src where i have the main.c wich is the tests ... ow should i organise all the test i will perform

### Assistant — ιστορική απάντηση

Since this is for your **diploma thesis**, I'd organize it as if it were a small research project rather than a single program. You'll probably end up testing **Falcon-512, Falcon-1024, ML-DSA, SLH-DSA**, measuring execution time, RAM, energy, etc. Keeping everything modular now will save you a lot of work later.

I would recommend something like this:

```text
PQC-Sign-MCU/
│
├── Makefile
├── README.md
│
├── src/
│   ├── common/
│   │   ├── helper.c
│   │   ├── helper.h
│   │   ├── timer.c          // later
│   │   ├── timer.h
│   │   ├── benchmark.c      // later
│   │   └── benchmark.h
│   │
│   ├── falcon512/
│   │   ├── keygen_test.c
│   │   ├── sign_test.c
│   │   ├── verify_test.c
│   │   ├── benchmark.c
│   │   └── main.c
│   │
│   ├── falcon1024/
│   │   ├── keygen_test.c
│   │   ├── sign_test.c
│   │   ├── verify_test.c
│   │   ├── benchmark.c
│   │   └── main.c
│   │
│   ├── mldsa/
│   │   └── ...
│   │
│   └── slhdsa/
│       └── ...
│
├── results/
│   ├── falcon512/
│   ├── falcon1024/
│   ├── mldsa/
│   └── slhdsa/
│
└── docs/
    ├── notes.md
    └── thesis_figures/
```

## Another approach (the one I personally prefer)

Instead of separating by algorithm, separate by **test**.

```text
src/
│
├── common/
│   ├── helper.c
│   ├── helper.h
│   └── ...
│
├── tests/
│   ├── test_keygen.c
│   ├── test_sign.c
│   ├── test_verify.c
│   ├── test_speed.c
│   ├── test_memory.c
│   ├── test_energy.c
│   └── test_all.c
│
└── algorithms/
    ├── falcon512/
    ├── falcon1024/
    ├── mldsa/
    └── slhdsa/
```

Then `test_keygen.c` can be compiled against Falcon-512 today, Falcon-1024 tomorrow, and ML-DSA next week with only a few `#include` or Makefile changes. This avoids duplicating almost identical test code.

## I think this fits your thesis best

From what we've discussed over the past few weeks, your goal is **to compare different PQC signature schemes on the STM32**, not just to get Falcon running. Because of that, I'd organize the project around **experiments** instead of algorithms.

For example, you'll eventually have experiments like:

```
Test 1: Key Generation
    Falcon-512
    Falcon-1024
    ML-DSA
    SLH-DSA

Test 2: Signing
    Falcon-512
    Falcon-1024
    ML-DSA
    SLH-DSA

Test 3: Verification
    Falcon-512
    Falcon-1024
    ML-DSA
    SLH-DSA

Test 4: Execution Time

Test 5: RAM Usage

Test 6: Flash Usage

Test 7: Energy Consumption
```

That mirrors how you'll likely present the results in your thesis, making it easier to maintain the code and write the experimental section.

I can also help you :chatgpt-content-reference{index="0"}, so your project scales cleanly as you add STM32 support, timing, RAM measurements, and energy measurements.

## 2026-07-31T12:00:58.878Z — 33c01a37-1ec9-4424-b734-c30f05bf0cf3

### Χρήστης

Help me design a professional directory structure similar to what academic benchmark suites (such as PQM4) use

### Assistant — ιστορική απάντηση

Since I know your project now, I'd design it the way a research repository is organized, not like a class assignment. The key principles are:

- **Separate algorithms from experiments.**
- **Never duplicate code** (helpers, timers, UART, energy measurement).
- **Every experiment should be reproducible** with its own executable.
- **Adding a new algorithm should require almost no changes.**

---

# Recommended directory structure

```text
PQC-Sign-MCU/
│
├── Makefile
├── README.md
├── .gitignore
│
├── external/                 # Third-party libraries
│   ├── PQClean/
│   ├── slhdsa-c/
│   └── liboqs/               # optional
│
├── include/                  # Project headers
│   ├── helper.h
│   ├── benchmark.h
│   ├── timer.h
│   ├── platform.h
│   └── config.h
│
├── src/
│   │
│   ├── common/
│   │   ├── helper.c
│   │   ├── benchmark.c
│   │   ├── timer.c
│   │   ├── random.c
│   │   └── uart.c
│   │
│   ├── algorithms/
│   │   ├── falcon512/
│   │   ├── falcon1024/
│   │   ├── mldsa/
│   │   └── slhdsa/
│   │
│   ├── platform/
│   │   ├── stm32/
│   │   ├── esp32/
│   │   └── host/
│   │
│   └── experiments/
│       ├── keygen/
│       ├── sign/
│       ├── verify/
│       ├── latency/
│       ├── memory/
│       ├── energy/
│       └── stress/
│
├── scripts/
│   ├── build.sh
│   ├── benchmark.sh
│   └── collect_results.py
│
├── results/
│   ├── falcon512/
│   ├── falcon1024/
│   ├── mldsa/
│   └── slhdsa/
│
├── docs/
│   ├── architecture.md
│   ├── experiment_plan.md
│   └── thesis_notes.md
│
└── figures/
```

---

# The most important folder

```
src/experiments/
```

This is where your thesis lives.

Instead of having one giant `main.c`, every experiment has its own entry point.

```
experiments/

keygen/
    main.c

sign/
    main.c

verify/
    main.c

latency/
    main.c

memory/
    main.c

energy/
    main.c
```

Each one answers exactly one research question.

For example,

```
keygen/main.c
```

does only

```
Generate keys

Print key sizes

Measure execution time

Repeat 1000 times
```

Nothing else.

---

# Algorithms

Keep each implementation isolated.

```
algorithms/

falcon512/

falcon1024/

mldsa/

slhdsa/
```

You normally won't edit these.

Think of them as libraries.

---

# Common

Everything reusable goes here.

```
common/

helper.c
```

prints arrays.

```
benchmark.c
```

contains things like

```c
start_timer();
stop_timer();
```

```
timer.c
```

contains

```
DWT cycle counter

HAL timer

POSIX timer
```

depending on the platform.

---

# Platform

Later you'll probably benchmark

Host PC

STM32

Maybe ESP32

Those files should never mix.

```
platform/

host/

stm32/

esp32/
```

The experiment shouldn't care what board it's running on.

---

# Results

Never print results once and lose them.

Store them.

```
results/

falcon512/

    keygen.csv

    sign.csv

    verify.csv

    energy.csv

falcon1024/

    ...
```

This makes plotting graphs for your thesis much easier.

---

# Documentation

Document everything while you work.

```
docs/

experiment_plan.md

architecture.md

meeting_notes.md

references.md
```

Future-you will thank present-you.

---

# I would also define one benchmark interface

Instead of writing algorithm-specific code everywhere:

```c
falcon_keygen();

mldsa_keygen();

slhdsa_keygen();
```

I'd create one generic interface.

```c
int pq_keygen(...);

int pq_sign(...);

int pq_verify(...);
```

Then each algorithm implements that interface.

For example

```
algorithms/

falcon512/

    pq.c

mldsa/

    pq.c

slhdsa/

    pq.c
```

Every experiment calls

```c
pq_keygen();

pq_sign();

pq_verify();
```

without caring which algorithm is underneath.

Changing from Falcon-512 to Falcon-1024 then becomes mostly a Makefile or configuration change rather than rewriting experiment code.

---

## If this were my thesis

I would organize the repository around **research experiments**, not around individual algorithms. The algorithms (Falcon-512, Falcon-1024, ML-DSA, SLH-DSA) become interchangeable modules, while the experiments (key generation, signing, verification, timing, memory, energy) remain the stable part of the project. This scales cleanly as your work grows and resembles the structure used by academic benchmarking projects such as PQM4.

## 2026-08-01T13:57:37.472Z — d1e8e8c7-af5c-4d59-b262-9f72ba1ab894

### Χρήστης

i will think about it ... now help me program the smt32

### Assistant — ιστορική απάντηση

Absolutely. Given everything we've done so far, I'd tackle the STM32 project in phases rather than trying to port everything at once.

## Phase 1: Get a minimal STM32 project running

Before bringing in Falcon, verify that the board and toolchain work.

1. Create a new STM32CubeIDE project for your board (the NUCLEO-H753ZI you've chosen).
2. Build it without changes.
3. Flash it to the board.
4. Make an LED blink.
5. Print `"Hello STM32"` over UART.

Once these work, you know:
- Compiler ✓
- Linker ✓
- Flashing ✓
- Debugger ✓
- UART ✓

---

## Phase 2: Move your helper code

Copy only your own code first:

```
helper.c
helper.h
```

Verify that

```c
print_hex(...)
```

still works on the STM32.

---

## Phase 3: Add Falcon

Don't copy your whole PC project.

Instead:

```
PQClean/
    common/
    crypto_sign/
        falcon-1024/
            clean/
```

Add those source files to the CubeIDE project.

Compile.

Fix one compiler error at a time.

Don't worry about timing or benchmarking yet.

---

## Phase 4: Run the same test

Your `main()` should initially be almost identical to the PC version:

```c
generate keypair

print public key

sign message

print signature

verify signature

print SUCCESS
```

The only difference is that instead of

```c
printf(...)
```

the output goes over the STM32 UART (or semihosting/SWO if you choose that).

---

## Phase 5: Add benchmarking

Only after Falcon works should you measure

- key generation time
- signing time
- verification time

The STM32H7 has a **DWT cycle counter**, which is ideal for precise benchmarking.

---

# I suggest we proceed together

Rather than jumping ahead, let's build this one step at a time. Here's the order I'd recommend:

1. ✅ Create the STM32CubeIDE project.
2. ✅ Verify the board with an LED blink.
3. ✅ Configure UART and print `"Hello STM32"`.
4. ✅ Integrate `helper.c`.
5. ✅ Compile the Falcon sources.
6. ✅ Generate a key pair.
7. ✅ Sign a message.
8. ✅ Verify the signature.
9. ✅ Measure execution time.
10. ✅ Measure RAM, Flash, and energy consumption.

That sequence keeps debugging manageable—if something breaks, we'll know exactly which step introduced the problem.

### First question

Which STM32 development environment are you using?

- **STM32CubeIDE** (recommended)
- **VS Code + CMake**
- **PlatformIO**
- **Keil MDK**
- **Something else**

Once I know that, I can give you the exact setup steps for your environment.



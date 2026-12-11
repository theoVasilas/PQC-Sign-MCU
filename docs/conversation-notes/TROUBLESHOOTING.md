# Build και αντιμετώπιση σφαλμάτων

## Ανακτηθείσα διαμόρφωση host

```make
CC = gcc
CFLAGS = -Wall -O2 -std=c99
ROOT = ../../PQC-libs/FN-DSA/PQClean
FALCON_DIR = $(ROOT)/crypto_sign/falcon-512/clean
COMMON_DIR = $(ROOT)/common
```

Πηγές Falcon που συζητήθηκαν: `codec.c`, `common.c`, `fft.c`, `fpr.c`, `keygen.c`, `pqclean.c`, `rng.c`, `sign.c`, `vrfy.c`. Η διαμόρφωση περιλάμβανε επίσης `main.c`, `fips202.c`, `randombytes.c`, include directories και linking με `-lm`. Το απόσπασμα C χρησιμοποιούσε μεγέθη από `api.h` και καλούσε `PQCLEAN_FALCON512_CLEAN_crypto_sign_keypair`.

| Αναφορά | Έλεγχος προς εκτέλεση |
|---|---|
| `No rule to make target …/codec.c` | Από τον φάκελο όπου εκτελείται το make, έλεγξε αν υπάρχει το αρχείο και αν το PQClean checkout είναι πλήρες. |
| `No rule to make target …/helper.c` | Έλεγξε τη θέση του `helper.c` και ευθυγράμμισε το `SRC` με το πραγματικό δέντρο. Κράτησε τις κοινές δηλώσεις σε header. |
| `Nothing to be done for 'all'` | Έλεγξε ποιο target επέλεξε το make και αν το υπάρχον binary είναι ενημερωμένο πριν κάνεις rebuild. |
| VS Code: `cannot open source file stdio.h` | Έλεγξε αν το workspace τρέχει σε WSL και αν το IntelliSense χρησιμοποιεί το ίδιο GCC με το build. |

Οι παραπάνω έλεγχοι είναι προτάσεις. Η επίλυσή τους δεν τεκμηριώνεται στα διαθέσιμα αποσπάσματα.


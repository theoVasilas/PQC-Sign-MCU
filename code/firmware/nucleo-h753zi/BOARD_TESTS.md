# NUCLEO-H753ZI — Δοκιμές στην πλακέτα

## Release με -O0

Η [ολοκληρωμένη εκτέλεση](../../../results/nucleo-h753zi/Release-O0/20261219_171415_608330/timings.csv)
περιλαμβάνει 57 χρόνους για 19 παραλλαγές. Η [αναφορά μνήμης](../../../results/nucleo-h753zi/Release-O0/20261219_171415_608330/memory.csv)
έχει μία γραμμή ανά παραλλαγή. Οι πρώτες τέσσερις παραλλαγές προέρχονται από
τη διακοπείσα εκτέλεση `20261219_170449_557047` και δεν μετρούν δεύτερη φορά.

## Παλαιότερες καταγραφές Debug

Η παρούσα ενότητα περιλαμβάνει επιβεβαιωμένες δοκιμές για **9 από τις 19 παραλλαγές**.
Η πιο πρόσφατη καταχώριση αφορά το [SPHINCS+-shake-256s-simple](#shake-256s).
Πρόσθετες καταγραφές υπάρχουν στις [σημειώσεις δοκιμών](../../../docs/my_notes.txt).

## Πρόοδος ανά παραλλαγή

Η παύλα δηλώνει ότι δεν έχει περαστεί αποτέλεσμα στον πίνακα. Το build και η εκτέλεση
στην πλακέτα καταγράφονται χωριστά. Οι δύο πρώτες επιβεβαιώσεις προέρχονται
από το [ιστορικό](../../../docs/Thesis%20Notes%20ChatGPT%20Notes.md#history) και αφορούν παλαιότερες εκδόσεις.

| Preset | Build | Εκτέλεση στη NUCLEO |
|---|---|---|
| `ml-dsa-44-debug` | Παλαιότερο test project | OK, προηγούμενη αναφορά |
| `ml-dsa-65-debug` | OK | OK, προηγούμενη αναφορά |
| `ml-dsa-87-debug` | OK | OK, σειριακή έξοδος 15/12/2026 |
| `falcon-512-debug` | OK | OK, 15/12/2026 · [Keygen, Sign, Verify με DWT και TIM2](../../../results/nucleo-h753zi/Debug/falcon-512-debug_20261215_tim2-01.csv) |
| `falcon-1024-debug` | OK | OK, 15/12/2026 · [Keygen, Sign, Verify με DWT και TIM2](../../../results/nucleo-h753zi/Debug/falcon-1024-debug_20261215_161154.csv) |
| `falcon-padded-512-debug` | OK | OK, 15/12/2026 · [Keygen, Sign, Verify με DWT και TIM2](../../../results/nucleo-h753zi/Debug/falcon-padded-512-debug_20261215_tim2-01.csv) |
| `falcon-padded-1024-debug` | OK | OK, 15/12/2026 · [Keygen, Sign, Verify με DWT και TIM2](../../../results/nucleo-h753zi/Debug/falcon-padded-1024-debug_20261215_tim2-01.csv) · HAL 0 ms στην εκκίνηση |
| `sphincs-sha2-128f-simple-debug` | OK | OK, 15/12/2026 · [Keygen, Sign, Verify με DWT και TIM2](../../../results/nucleo-h753zi/Debug/sphincs-sha2-128f-simple-debug_20261215_tim2-01.csv) |
| `sphincs-sha2-128s-simple-debug` | — | — |
| `sphincs-sha2-192f-simple-debug` | — | — |
| `sphincs-sha2-192s-simple-debug` | — | — |
| `sphincs-sha2-256f-simple-debug` | — | — |
| `sphincs-sha2-256s-simple-debug` | — | — |
| `sphincs-shake-128f-simple-debug` | — | — |
| `sphincs-shake-128s-simple-debug` | — | — |
| `sphincs-shake-192f-simple-debug` | — | — |
| `sphincs-shake-192s-simple-debug` | — | — |
| `sphincs-shake-256f-simple-debug` | — | — |
| `sphincs-shake-256s-simple-debug` | OK | OK · [Keygen, Sign, Verify με DWT και TIM2](../../../results/nucleo-h753zi/Debug/sphincs-shake-256s-simple-debug_20261218_142934.csv) |

## Σειριακή έξοδος που δόθηκε στις 15/12/2026

Και οι τρεις δοκιμές πέρασαν την παραγωγή κλειδιών, την υπογραφή, την επαλήθευση
και την απόρριψη αλλοιωμένης υπογραφής.

| Αλγόριθμος | Ένδειξη keygen (κύκλοι) | Ένδειξη keygen (μs) | Υπογραφή (bytes) | Χρονομέτρηση |
|---|---:|---:|---:|---|
| ML-DSA-87 | 36818807 | 575293 | 4627 | Ένα δείγμα |
| Falcon-512 | 1120697820 | 17510903 | 656 | Ένα δείγμα |
| Falcon-1024 | 1055120757 | 16486261 | 1273 | Εξαιρείται από συγκρίσεις λόγω πιθανής υπερχείλισης |

Ο πίνακας συνοψίζει την πρώτη εκτέλεση κάθε αλγορίθμου στα 64 MHz.
Η τότε έκδοση της [pqc_test](Core/Src/pqc_test.c) μετρούσε μόνο την παραγωγή
κλειδιών μαζί με το RNG. Διαιρούσε τους κύκλους με 64
και κρατούσε το ακέραιο μέρος για τα μs. Τα timestamps του serial monitor
δεν χρησιμοποιούνται για μέτρηση υπογραφής ή επαλήθευσης.

Τα αντίστοιχα τοπικά builds είναι Debug (`-O0 -g3`). Και στα τρία αρχεία
`.map` η δέσμευση stack είναι 256 KiB στην AXI SRAM
(`_sstack = 0x24040000`, `_estack = 0x24080000`), σύμφωνα με το
[linker script](platform/STM32H753xx_AXI_STACK.ld). Η αναφορά σε 96 KiB
στο [κεφάλαιο μνήμης](../../../docs/Thesis%20Notes%20ChatGPT%20Notes.md#memory) αφορά την παλιά διάταξη.
Η μέγιστη χρήση stack κατά την εκτέλεση παραμένει άγνωστη.

### ML-DSA-87

```text
Core clock: 64000000 Hz
ML-DSA-87: key generation...
Key generation OK
Keygen: 36818807 cycles, 575293 us
Signing...
Signing OK: 4627 bytes
Verification OK
Modified signature rejected: OK
Welcome to STM32 world !
```

### Falcon-512

```text
13:59:29:733 -> Core clock: 64000000 Hz
13:59:29:736 -> Falcon-512: key generation...
13:59:47:196 -> Key generation OK
13:59:47:198 -> Keygen: 1120697820 cycles, 17510903 us
13:59:47:203 -> Signing...
13:59:53:163 -> Signing OK: 656 bytes
13:59:53:240 -> Verification OK
13:59:53:241 -> Modified signature rejected: OK
13:59:53:245 -> Welcome to STM32 world !
```

### Falcon-1024

Τοπικό build `falcon-1024-debug`, Arm GCC 14.3.1, `-O0 -g3 -fstack-usage`.
Το HEAD του PQC-Sign-MCU κατά τον έλεγχο ήταν `da4d8b9`.
SHA-256 του τοπικού `nucleo-h753zi.elf` πριν από τυχόν επόμενο build
`20934982D334984446BE5375C05CE3E27F9B431564E56FA2D6D4D0AD07C79954`.

| Περιοχή | Αναφορά linker | Χωρητικότητα |
|---|---:|---:|
| FLASH | 127060 B | 2 MiB |
| DTCMRAM | 6784 B | 128 KiB |
| STACKRAM | 256 KiB δεσμευμένα | 256 KiB |
| RAM | 0 B | 256 KiB |
| RAM_D2 | 0 B | 288 KiB |
| RAM_D3 | 0 B | 64 KiB |
| ITCMRAM | 0 B | 64 KiB |

Το `pqclean.c.su` αναφέρει 33896 B για το frame της `crypto_sign_keypair`,
82040 B για τη `do_sign` και 8248 B για τη `do_verify`. Κάθε τιμή αφορά
μία συνάρτηση και δεν περιλαμβάνει τις κλήσεις της.

```text
14:34:07:751 -> Core clock: 64000000 Hz
14:34:07:753 -> Falcon-1024: key generation...
14:35:31:092 -> Key generation OK
14:35:31:094 -> Keygen: 1055120757 cycles, 16486261 us
14:35:31:097 -> Signing...
14:35:44:119 -> Signing OK: 1273 bytes
14:35:44:273 -> Verification OK
14:35:44:275 -> Modified signature rejected: OK
14:35:44:278 -> Welcome to STM32 world !
```

**Έλεγχος χρόνου keygen.** Μεταξύ των δύο μηνυμάτων για την παραγωγή
κλειδιών μεσολάβησαν 83,339 s σύμφωνα με το serial monitor. Ο
[`DWT->CYCCNT`](Drivers/CMSIS/Include/core_cm7.h) είναι 32 bit. Στα 64 MHz
η διαφορά δύο αναγνώσεων χάνει μία πλήρη περίοδο ανά 67,108864 s.
Αν χάθηκε μία περίοδος, προκύπτουν `(1055120757 + 2^32) / 64000000 ≈ 83,595 s`.
Τα timestamps του υπολογιστή υποστηρίζουν αυτή την εκτίμηση, αλλά δεν
καθορίζουν με ακρίβεια τον χρόνο στην πλακέτα. Το δείγμα αυτό εξαιρείται.
Η νέα εκτέλεση στις 16:11 με DWT και TIM2 καταγράφεται παρακάτω.

### Falcon-1024 — Επανάληψη με DWT και HAL_GetTick, 15/12/2026

Οι τέσσερις λειτουργικοί έλεγχοι πέρασαν. Και οι τρεις χρονομετρήσεις
εξαιρούνται από συγκρίσεις. Η διαφορά των αναγνώσεων του `HAL_GetTick()`
ήταν 0 ms σε κάθε πράξη, οπότε δεν επιβεβαιώνεται το πλήθος των περιόδων
του DWT. Η αιτία παραμένει υπό διερεύνηση.

```text
15:20:10:045 -> Core clock: 64000000 Hz
15:20:10:048 -> Falcon-1024: key generation...
15:20:57:743 -> Key generation OK
15:20:57:744 -> Keygen: timing INVALID (DWT low32=3061548396, HAL=0 ms)
15:20:57:749 -> Signing...
15:21:10:963 -> Signing OK: 1271 bytes
15:21:10:965 -> Sign: timing INVALID (DWT low32=848300211, HAL=0 ms)
15:21:10:971 -> Verifying...
15:21:11:140 -> Verification OK
15:21:11:141 -> Verify: timing INVALID (DWT low32=9711603, HAL=0 ms)
15:21:11:141 -> Modified signature rejected: OK
15:21:11:141 -> Welcome to STM32 world !
```

### Falcon-1024 — DWT και TIM2, 15/12/2026, 16:11

Πέρασαν η παραγωγή κλειδιών, η υπογραφή (1272 bytes), η επαλήθευση
και η απόρριψη της αλλοιωμένης υπογραφής. Το [CSV της εκτέλεσης](../../../results/nucleo-h753zi/Debug/falcon-1024-debug_20261215_161154.csv)
περιέχει ένα δείγμα ανά πράξη στα 64 MHz. Η κεφαλίδα προέρχεται από
την `pqc_timer_print_header()` στο [pqc_timer.c](Core/Src/pqc_timer.c).

| Πράξη | Συνολικοί κύκλοι | Χρόνος DWT (μs) | TIM2 (μs) | Πλήρεις περίοδοι DWT |
|---|---:|---:|---:|---:|
| Keygen | 9926763066 | 155105672 | 155105674 | 2 |
| Sign | 851157535 | 13299336 | 13299338 | 0 |
| Verify | 9715419 | 151803 | 151804 | 0 |

Για το Keygen ισχύει `1336828474 + 2 × 4294967296 = 9926763066` κύκλοι.
Η μέγιστη απόλυτη διαφορά από τον TIM2 πριν από την αποκοπή στο μs
ήταν 1,515625 μs (Sign), εντός της ανοχής των 10 μs. Το απόσπασμα
ξεκινά μετά τον έλεγχο εκκίνησης, οπότε η κατάσταση του HAL tick παραμένει άγνωστη.

```text
16:11:54:755 -> Falcon-1024: key generation...
16:14:29:399 -> Key generation OK
16:14:29:401 -> CSV,Falcon-1024,Keygen,1,1336828474,155105674,2,9926763066,155105.672,64000000,OK
16:14:29:409 -> Keygen: 9926763066 cycles, 155105672 us (TIM2=155105674 us, wraps=2)
16:14:29:416 -> Signing...
16:14:42:676 -> Signing OK: 1272 bytes
16:14:42:679 -> CSV,Falcon-1024,Sign,1,851157535,13299338,0,851157535,13299.336,64000000,OK
16:14:42:686 -> Sign: 851157535 cycles, 13299336 us (TIM2=13299338 us, wraps=0)
16:14:42:692 -> Verifying...
16:14:42:845 -> Verification OK
16:14:42:846 -> CSV,Falcon-1024,Verify,1,9715419,151804,0,9715419,151.803,64000000,OK
16:14:42:853 -> Verify: 9715419 cycles, 151803 us (TIM2=151804 us, wraps=0)
16:14:42:859 -> Modified signature rejected: OK
16:14:42:862 -> Welcome to STM32 world !
```

### Falcon-512 — Επανάληψη με DWT και TIM2, 15/12/2026

Πέρασαν η παραγωγή κλειδιών, η υπογραφή (657 bytes), η επαλήθευση και η
απόρριψη της αλλοιωμένης υπογραφής. Το [CSV της εκτέλεσης](../../../results/nucleo-h753zi/Debug/falcon-512-debug_20261215_tim2-01.csv)
περιέχει ένα δείγμα ανά πράξη στα 64 MHz. Η έξοδος της COM12 δεν περιλαμβάνει ώρα.

| Πράξη | Συνολικοί κύκλοι | Χρόνος DWT (μs) | TIM2 (μs) | Πλήρεις περίοδοι DWT |
|---|---:|---:|---:|---:|
| Keygen | 2033256002 | 31769625 | 31769626 | 0 |
| Sign | 388163001 | 6065046 | 6065048 | 0 |
| Verify | 4724661 | 73822 | 73824 | 0 |

Στον έλεγχο εκκίνησης ο DWT έδωσε 5001,75 μs, ο TIM2 5003 μs και το HAL
προχώρησε κατά 5 ms. Στις τρεις πράξεις η μεγαλύτερη απόλυτη απόκλιση
DWT και TIM2 πριν από την αποκοπή στο μs ήταν 1,171875 μs (Verify).
Το προηγούμενο δείγμα Keygen των 17,510903 s παραμένει χωριστά, καθώς
προέρχεται από την παλαιότερη έκδοση χωρίς TIM2.

```text
---- Opened the serial port COM12 ----
Timer check: DWT=320112 cycles, TIM2=5003 us, HAL=5 ms
Core clock: 64000000 Hz
CSV,Algorithm,Operation,Iteration,DWT_Raw_Cycles,TIM2_us,Wraps,Total_Cycles,Time_ms,Core_Hz,Status
Falcon-512: key generation...
Key generation OK
CSV,Falcon-512,Keygen,1,2033256002,31769626,0,2033256002,31769.625,64000000,OK
Keygen: 2033256002 cycles, 31769625 us (TIM2=31769626 us, wraps=0)
Signing...
Signing OK: 657 bytes
CSV,Falcon-512,Sign,1,388163001,6065048,0,388163001,6065.046,64000000,OK
Sign: 388163001 cycles, 6065046 us (TIM2=6065048 us, wraps=0)
Verifying...
Verification OK
CSV,Falcon-512,Verify,1,4724661,73824,0,4724661,73.822,64000000,OK
Verify: 4724661 cycles, 73822 us (TIM2=73824 us, wraps=0)
Modified signature rejected: OK
Welcome to STM32 world !
```

### Falcon-padded-512 — DWT και TIM2, 15/12/2026

Το `falcon-padded-512-debug` ολοκληρώθηκε με exit code 0 σε 13,574 s.
Στην COM12 επιβεβαιώθηκαν η παραγωγή κλειδιών, η υπογραφή, η επαλήθευση
και η απόρριψη της αλλοιωμένης υπογραφής. Η υπογραφή είχε το αναμενόμενο
σταθερό μήκος των 666 bytes. Το [CSV της εκτέλεσης](../../../results/nucleo-h753zi/Debug/falcon-padded-512-debug_20261215_tim2-01.csv)
περιέχει ένα δείγμα ανά πράξη στα 64 MHz.

| Πράξη | Συνολικοί κύκλοι | Χρόνος DWT (μs) | TIM2 (μs) | Πλήρεις περίοδοι DWT |
|---|---:|---:|---:|---:|
| Keygen | 1187055985 | 18547749 | 18547750 | 0 |
| Sign | 387959425 | 6061866 | 6061867 | 0 |
| Verify | 4763373 | 74427 | 74428 | 0 |

Στον έλεγχο εκκίνησης ο DWT έδωσε 5001,46875 μs, ο TIM2 5003 μs και το HAL
προχώρησε κατά 5 ms. Στις τρεις πράξεις η μέγιστη απόλυτη απόκλιση DWT και
TIM2 πριν από την αποκοπή στο μs ήταν 0,984375 μs (Sign).

| Περιοχή | Αναφορά linker | Χωρητικότητα |
|---|---:|---:|
| FLASH | 129316 B | 2 MiB |
| DTCMRAM | 4072 B | 128 KiB |
| STACKRAM | 256 KiB δεσμευμένα | 256 KiB |
| RAM | 0 B | 256 KiB |
| RAM_D2 | 0 B | 288 KiB |
| RAM_D3 | 0 B | 64 KiB |
| ITCMRAM | 0 B | 64 KiB |

Το `pqclean.c.su` αναφέρει 17000 B για την `crypto_sign_keypair`, 41080 B
για τη `do_sign` και 4152 B για τη `do_verify`. Πρόκειται για επιμέρους
stack frames. Η μέγιστη χρήση stack κατά την εκτέλεση παραμένει άγνωστη.
SHA-256 του τοπικού ELF στο `build/falcon-padded-512-debug/`
`2BAAD032D75421CA7F13A651407D93F998D78C44A2E31B4F06FFF3A006BEDBDF`.

```text
---- Opened the serial port COM12 ----
Timer check: DWT=320094 cycles, TIM2=5003 us, HAL=5 ms
Core clock: 64000000 Hz
CSV,Algorithm,Operation,Iteration,DWT_Raw_Cycles,TIM2_us,Wraps,Total_Cycles,Time_ms,Core_Hz,Status
Falcon-padded-512: key generation...
Key generation OK
CSV,Falcon-padded-512,Keygen,1,1187055985,18547750,0,1187055985,18547.749,64000000,OK
Keygen: 1187055985 cycles, 18547749 us (TIM2=18547750 us, wraps=0)
Signing...
Signing OK: 666 bytes
CSV,Falcon-padded-512,Sign,1,387959425,6061867,0,387959425,6061.866,64000000,OK
Sign: 387959425 cycles, 6061866 us (TIM2=6061867 us, wraps=0)
Verifying...
Verification OK
CSV,Falcon-padded-512,Verify,1,4763373,74428,0,4763373,74.427,64000000,OK
Verify: 4763373 cycles, 74427 us (TIM2=74428 us, wraps=0)
Modified signature rejected: OK
Welcome to STM32 world !
```

### Falcon-padded-1024 — DWT και TIM2, 15/12/2026

Το `falcon-padded-1024-debug` ολοκληρώθηκε με exit code 0 σε 13,216 s.
Στην πλακέτα πέρασαν η παραγωγή κλειδιών, η υπογραφή, η επαλήθευση και
η απόρριψη της αλλοιωμένης υπογραφής. Η υπογραφή είχε το αναμενόμενο
σταθερό μήκος των 1280 bytes. Το [CSV της εκτέλεσης](../../../results/nucleo-h753zi/Debug/falcon-padded-1024-debug_20261215_tim2-01.csv)
περιέχει ένα δείγμα ανά πράξη στα 64 MHz.

| Πράξη | Συνολικοί κύκλοι | Χρόνος DWT (μs) | TIM2 (μs) | Πλήρεις περίοδοι DWT |
|---|---:|---:|---:|---:|
| Keygen | 6438175363 | 100596490 | 100596491 | 1 |
| Sign | 847191705 | 13237370 | 13237371 | 0 |
| Verify | 9683480 | 151304 | 151305 | 0 |

Για το Keygen ισχύει `2143208067 + 4294967296 = 6438175363` κύκλοι.
Η μέγιστη απόλυτη διαφορά DWT και TIM2 πριν από την αποκοπή στο μs
ήταν 0,953125 μs (Keygen), εντός της ανοχής των 10 μs.

**Διαγνωστικό εκκίνησης.** Ο DWT έδωσε 5001,5625 μs και ο TIM2 5003 μs.
Η τιμή της `HAL_GetTick()` έμεινε ίδια σε αυτό το διάστημα. Το `CTRL=0x10007`
δείχνει ενεργό SysTick με ενεργοποιημένη διακοπή και το `LOAD=63999`
αντιστοιχεί σε 1 ms στα 64 MHz. Η αιτία της μηδενικής διαφοράς παραμένει
άγνωστη. Οι χρονομετρήσεις των τριών πράξεων χρησιμοποιούν DWT και TIM2.
Για συγκρίσεις επιδόσεων χρειάζεται επανάληψη με ίδιες συνθήκες διακοπών.

| Περιοχή | Αναφορά linker | Χωρητικότητα |
|---|---:|---:|
| FLASH | 129316 B | 2 MiB |
| DTCMRAM | 6600 B | 128 KiB |
| STACKRAM | 256 KiB δεσμευμένα | 256 KiB |
| RAM | 0 B | 256 KiB |
| RAM_D2 | 0 B | 288 KiB |
| RAM_D3 | 0 B | 64 KiB |
| ITCMRAM | 0 B | 64 KiB |

Το `pqclean.c.su` αναφέρει 33896 B για την `crypto_sign_keypair`, 82040 B
για τη `do_sign` και 8248 B για τη `do_verify`. Πρόκειται για επιμέρους
stack frames. Η μέγιστη χρήση stack κατά την εκτέλεση παραμένει άγνωστη.
SHA-256 του τοπικού ELF στο `build/falcon-padded-1024-debug/`
`A2A045B270F2CD7A227DB3D61376B5DB781222B4AFA5C3E0880EB3E8EFF0E792`.

```text
Timer check: DWT=320100 cycles, TIM2=5003 us, HAL=0 ms
HAL tick stalled: PRIMASK=0 BASEPRI=0 FAULTMASK=0 SysTick CTRL=0x10007 LOAD=63999 VTOR=0x8000000
Core clock: 64000000 Hz
CSV,Algorithm,Operation,Iteration,DWT_Raw_Cycles,TIM2_us,Wraps,Total_Cycles,Time_ms,Core_Hz,Status
Falcon-padded-1024: key generation...
Key generation OK
CSV,Falcon-padded-1024,Keygen,1,2143208067,100596491,1,6438175363,100596.490,64000000,OK
Keygen: 6438175363 cycles, 100596490 us (TIM2=100596491 us, wraps=1)
Signing...
Signing OK: 1280 bytes
CSV,Falcon-padded-1024,Sign,1,847191705,13237371,0,847191705,13237.370,64000000,OK
Sign: 847191705 cycles, 13237370 us (TIM2=13237371 us, wraps=0)
Verifying...
Verification OK
CSV,Falcon-padded-1024,Verify,1,9683480,151305,0,9683480,151.304,64000000,OK
Verify: 9683480 cycles, 151304 us (TIM2=151305 us, wraps=0)
Modified signature rejected: OK
Welcome to STM32 world !
```

### SPHINCS+-sha2-128f-simple — DWT και TIM2, 15/12/2026

Το τοπικό build `sphincs-sha2-128f-simple-debug` αντιστοιχεί στην παραλλαγή
που αναφέρει η COM12. Πέρασαν η παραγωγή κλειδιών, η υπογραφή, η επαλήθευση
και η απόρριψη της αλλοιωμένης υπογραφής. Το μήκος της υπογραφής ήταν
17088 bytes, όπως ορίζει το `api.h` της παραλλαγής. Το [CSV της εκτέλεσης](../../../results/nucleo-h753zi/Debug/sphincs-sha2-128f-simple-debug_20261215_tim2-01.csv)
περιέχει ένα δείγμα ανά πράξη στα 64 MHz.

| Πράξη | Συνολικοί κύκλοι | Χρόνος DWT (μs) | TIM2 (μs) | Πλήρεις περίοδοι DWT |
|---|---:|---:|---:|---:|
| Keygen | 94480822 | 1476262 | 1476264 | 0 |
| Sign | 2226583064 | 34790360 | 34790361 | 0 |
| Verify | 154252488 | 2410195 | 2410196 | 0 |

Στον έλεγχο εκκίνησης ο DWT έδωσε 5001,78125 μs, ο TIM2 5003 μs και το HAL
προχώρησε κατά 5 ms. Στις τρεις πράξεις η μεγαλύτερη απόλυτη απόκλιση
DWT και TIM2 πριν από την αποκοπή στο μs ήταν 1,15625 μs (Keygen).

Από το τοπικό `nucleo-h753zi.map` προκύπτουν 57064 B στη FLASH και
18400 B στη DTCMRAM, μαζί με τη δέσμευση heap. Ο linker δεσμεύει
256 KiB στη STACKRAM. Στο `sign.c.su` τα επιμέρους stack frames είναι
64 B για την `crypto_sign_keypair`, 240 B για την `crypto_sign_signature`
και 824 B για την `crypto_sign_verify`. Η μέγιστη χρήση stack κατά την
εκτέλεση παραμένει άγνωστη.

SHA-256 του τοπικού ELF στο `build/sphincs-sha2-128f-simple-debug/`
`28027ECB1A6DB62741F5CDEF3B094E1DA15D1E3F1A4644FD3270FFEE5D002A4D`.

```text
---- Opened the serial port COM12 ----
Timer check: DWT=320114 cycles, TIM2=5003 us, HAL=5 ms
Core clock: 64000000 Hz
CSV,Algorithm,Operation,Iteration,DWT_Raw_Cycles,TIM2_us,Wraps,Total_Cycles,Time_ms,Core_Hz,Status
SPHINCS+-sha2-128f-simple: key generation...
Key generation OK
CSV,SPHINCS+-sha2-128f-simple,Keygen,1,94480822,1476264,0,94480822,1476.262,64000000,OK
Keygen: 94480822 cycles, 1476262 us (TIM2=1476264 us, wraps=0)
Signing...
Signing OK: 17088 bytes
CSV,SPHINCS+-sha2-128f-simple,Sign,1,2226583064,34790361,0,2226583064,34790.360,64000000,OK
Sign: 2226583064 cycles, 34790360 us (TIM2=34790361 us, wraps=0)
Verifying...
Verification OK
CSV,SPHINCS+-sha2-128f-simple,Verify,1,154252488,2410196,0,154252488,2410.195,64000000,OK
Verify: 154252488 cycles, 2410195 us (TIM2=2410196 us, wraps=0)
Modified signature rejected: OK
Welcome to STM32 world !
```

<a id="shake-256s"></a>

## SPHINCS+-shake-256s-simple — DWT και TIM2

Στη NUCLEO-H753ZI στα 64 MHz η παραγωγή υπογραφής χρειάστηκε
**1 ώρα, 20 λεπτά και 24,209 δευτερόλεπτα**. Η επαλήθευση πέτυχε και
η πλακέτα απέρριψε την αλλοιωμένη υπογραφή. Το μήκος της υπογραφής ήταν
**29 792 bytes**, όπως ορίζει το [api.h](../../../external/PQClean/crypto_sign/sphincs-shake-256s-simple/clean/api.h).
Το [CSV της εκτέλεσης](../../../results/nucleo-h753zi/Debug/sphincs-shake-256s-simple-debug_20261218_142934.csv) περιέχει ένα δείγμα
ανά πράξη για το preset `sphincs-shake-256s-simple-debug`.

| Πράξη | Συνολικοί κύκλοι | Χρόνος DWT (μs) | TIM2 (μs) | Πλήρεις περίοδοι DWT | Κατάσταση |
|---|---:|---:|---:|---:|---|
| Keygen | 26060761390 | 407199396 | 407199397 | 6 | OK |
| Sign | 308749349444 | 4824208585 | 4824208586 | 71 | OK |
| Verify | 447004963 | 6984452 | 6984454 | 0 | OK |

### Έλεγχος χρονομέτρησης

Στην εκκίνηση ο DWT κατέγραψε 320100 κύκλους (5001,5625 μs), ο TIM2
5002 μs και το HAL 5 ms. Η μέγιστη απόλυτη διαφορά DWT και TIM2 στις
τρεις πράξεις, πριν από την αποκοπή στο μs, ήταν 1,453125 μs (Verify).

Η υπογραφή ξεπέρασε μία πλήρη περίοδο του TIM2. Με τη διόρθωση της
υπερχείλισης προκύπτουν `2³² + 529241290 = 4824208586 μs`.
Αντίστοιχα, ο DWT δίνει `71 × 2³² + 3806671428 = 308749349444` κύκλους.
Οι δύο χρόνοι διαφέρουν κατά 0,9375 μs.

Μεταξύ των μηνυμάτων `Signing...` και `Signing OK` ο υπολογιστής κατέγραψε
4809,658 s, περίπου 14,55 s λιγότερα από τον χρόνο που προκύπτει με την
ονομαστική συχνότητα των 64 MHz. Ο πίνακας χρησιμοποιεί τις μετρήσεις
της πλακέτας. Οι δύο μετρητές μοιράζονται την ίδια πηγή ρολογιού και
η συμφωνία τους δεν επαληθεύει την απόλυτη ακρίβεια αυτής της συχνότητας.

### Στοιχεία του τοπικού build

Ο linker αναφέρει 53348 B στη FLASH και 31200 B στη DTCMRAM. Η δέσμευση
στη STACKRAM είναι 256 KiB. Το `sign.c.su` δίνει 112 B για το frame της
`crypto_sign_keypair`, 312 B για τη `crypto_sign_signature` και 2480 B
για τη `crypto_sign_verify`. Η μέγιστη χρήση stack κατά την εκτέλεση
παραμένει άγνωστη.

Το τοπικό ELF δημιουργήθηκε στις 18/12/2026 στις 14:29:08. Η ημερομηνία
στο όνομα του CSV βασίζεται στο τοπικό build και στις σημειώσεις.
Το σειριακό log δίνει μόνο ώρα. Το SHA-256 του τοπικού ELF είναι
`DF5A9C59741C0BD63F6E9C46C79CA2D67477CE7DA65C62D96C7AD2823DFEA532`.

### Σειριακή έξοδος

```text
14:29:34:707 -> Timer check: DWT=320100 cycles, TIM2=5002 us, HAL=5 ms
14:29:34:714 -> Core clock: 64000000 Hz
14:29:34:715 -> CSV,Algorithm,Operation,Iteration,DWT_Raw_Cycles,TIM2_us,Wraps,Total_Cycles,Time_ms,Core_Hz,Status
14:29:34:725 -> SPHINCS+-shake-256s-simple: key generation...
14:36:20:747 -> Key generation OK
14:36:20:748 -> CSV,SPHINCS+-shake-256s-simple,Keygen,1,290957614,407199397,6,26060761390,407199.396,64000000,OK
14:36:20:757 -> Keygen: 26060761390 cycles, 407199396 us (TIM2=407199397 us, wraps=6)
14:36:20:764 -> Signing...
15:56:30:422 -> Signing OK: 29792 bytes
15:56:30:424 -> CSV,SPHINCS+-shake-256s-simple,Sign,1,3806671428,4824208586,71,308749349444,4824208.585,64000000,OK
15:56:30:434 -> Sign: 308749349444 cycles, 4824208585 us (TIM2=4824208586 us, wraps=71)
15:56:30:440 -> Verifying...
15:56:37:405 -> Verification OK
15:56:37:406 -> CSV,SPHINCS+-shake-256s-simple,Verify,1,447004963,6984454,0,447004963,6984.452,64000000,OK
15:56:37:415 -> Verify: 447004963 cycles, 6984452 us (TIM2=6984454 us, wraps=0)
15:56:44:190 -> Modified signature rejected: OK
15:56:44:192 -> Welcome to STM32 world !
```

## Οδηγίες επανάληψης με DWT και TIM2

Το firmware μετρά χωριστά Keygen, Sign και Verify. Η τρέχουσα ρύθμιση
είναι HSI 64 MHz, APB1 /1 και TIM2 στα 1 MHz (PSC 63, ARR 0xFFFFFFFF).
Η αρχικοποίηση υπολογίζει το PSC από το PCLK1 και απορρίπτει άλλους
διαιρέτες APB1. Ο TIM2 δεσμεύεται αποκλειστικά από το `pqc_timer.c`.
Το `HAL_GetTick()` χρησιμοποιείται μόνο για διάγνωση στην εκκίνηση.

1. Με το preset της αντίστοιχης παραλλαγής, άνοιξε το UART στα 115200 8N1
   και κάνε reset χωρίς breakpoints. Στο `Timer check` αναμένονται περίπου
   320000 κύκλοι και 5000 μs. Αν αποτύχει ο έλεγχος, η δοκιμή σταματά.
2. Κράτησε τις γραμμές που αρχίζουν με `CSV,` και αφαίρεσε το πρόθεμα
   μαζί με τυχόν timestamps του τερματικού. Κάθε εκκίνηση δίνει μία
   επανάληψη ανά πράξη. Έλεγξε και το `Modified signature rejected: OK`.
3. Το `DWT_Raw_Cycles` είναι η διαφορά modulo 2³². Το `Wraps` μετρά τις
   πλήρεις περιόδους που λείπουν από τη διαφορά, ανεξάρτητα από την αρχική
   τιμή του DWT. Ισχύει `Total_Cycles = DWT_Raw_Cycles + Wraps × 2³²`.
   Το `Time_ms` προκύπτει από τους συνολικούς κύκλους και το `Core_Hz`,
   με αποκοπή στο μs. Απόκλιση από το `TIM2_us` πάνω από 10 μs δίνει
   `INVALID` και κενά υπολογιζόμενα πεδία. Εξαίρεσε αυτές τις γραμμές.

Στην αρχή κάθε πράξης το firmware μηδενίζει τον TIM2 και καθαρίζει τη
σημαία υπερχείλισης (`UIF`). Στο τέλος σταματά τον μετρητή και προσθέτει
2³² μs αν έχει τεθεί η σημαία. Το `TIM2_us` μπορεί πλέον να ξεπεράσει
τα 32 bit. Η σημαία καταγράφει μόνο μία υπερχείλιση. Κάθε πράξη πρέπει
να διαρκεί **λιγότερο από 8589,934592 s** (περίπου 2 ώρες και 23 λεπτά),
με σταθερά ρολόγια και χωρίς παύση των μετρητών.

Για το `sphincs-shake-256s-simple-debug` στα 64 MHz, το `Signing...`
μπορεί να παραμείνει στην οθόνη πάνω από μία ώρα. Η υπογραφή περιλαμβάνει
FORS και οκτώ επίπεδα Merkle. Η σειριακή έξοδος συνεχίζεται μετά την
επιστροφή της συνάρτησης. Αναμένονται `Signing OK: 29792 bytes`,
`Verification OK` και `Modified signature rejected: OK`.

Σε παλαιότερο firmware που μετρούσε μόνο τη διαφορά των 32 bit του TIM2,
απόρριψε χρόνους πράξεων που διήρκεσαν 4294,967296 s ή περισσότερο, ακόμη
και με ένδειξη `OK`. Στα 64 MHz μία περίοδος TIM2 αντιστοιχεί ακριβώς
σε 64 περιόδους DWT, οπότε ο έλεγχος απόκλισης δεν εντοπίζει την απώλεια.

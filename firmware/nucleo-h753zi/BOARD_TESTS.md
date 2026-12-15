# NUCLEO-H753ZI — Δοκιμές στην πλακέτα

Στις 15/12/2026 έχουμε επιβεβαίωση λειτουργίας για **4 από τις 19 παραλλαγές**.
Επόμενο preset στη σειρά του [CMakePresets.json](CMakePresets.json) είναι το `falcon-1024-debug`.

## Πρόοδος ανά παραλλαγή

Η παύλα σημαίνει ότι δεν έχει καταγραφεί αποτέλεσμα. Το build και η εκτέλεση
στην πλακέτα καταγράφονται χωριστά. Οι δύο πρώτες επιβεβαιώσεις προέρχονται
από το [ιστορικό](../../docs/history.txt) και αφορούν παλαιότερες εκδόσεις.

| Preset | Build | Εκτέλεση στη NUCLEO |
|---|---|---|
| `ml-dsa-44-debug` | Παλαιότερο test project | OK, προηγούμενη αναφορά |
| `ml-dsa-65-debug` | OK | OK, προηγούμενη αναφορά |
| `ml-dsa-87-debug` | OK | OK, σειριακή έξοδος 15/12/2026 |
| `falcon-512-debug` | OK | OK, σειριακή έξοδος 15/12/2026 |
| `falcon-1024-debug` | — | — |
| `falcon-padded-512-debug` | — | — |
| `falcon-padded-1024-debug` | — | — |
| `sphincs-sha2-128f-simple-debug` | — | — |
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
| `sphincs-shake-256s-simple-debug` | — | — |

## Σειριακή έξοδος που δόθηκε στις 15/12/2026

Και οι δύο δοκιμές πέρασαν την παραγωγή κλειδιών, την υπογραφή, την επαλήθευση
και την απόρριψη αλλοιωμένης υπογραφής.

| Αλγόριθμος | Keygen (κύκλοι) | Keygen (μs) | Υπογραφή (bytes) |
|---|---:|---:|---:|
| ML-DSA-87 | 36818807 | 575293 | 4627 |
| Falcon-512 | 1120697820 | 17510903 | 656 |

Ένα δείγμα ανά αλγόριθμο στα 64 MHz. Η [pqc_test](Core/Src/pqc_test.c)
μετρά μόνο την παραγωγή κλειδιών μαζί με το RNG. Διαιρεί τους κύκλους με 64
και κρατά το ακέραιο μέρος για τα μs. Τα timestamps του serial monitor
δεν χρησιμοποιούνται για μέτρηση υπογραφής ή επαλήθευσης.

Τα αντίστοιχα τοπικά builds είναι Debug (`-O0 -g3`). Και στα δύο αρχεία
`.map` η δέσμευση stack είναι 256 KiB στην AXI SRAM
(`_sstack = 0x24040000`, `_estack = 0x24080000`), σύμφωνα με το
[linker script](platform/STM32H753xx_AXI_STACK.ld). Η αναφορά σε 96 KiB
στο [STACK_USAGE.md](../../docs/STACK_USAGE.md) αφορά την παλιά διάταξη.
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

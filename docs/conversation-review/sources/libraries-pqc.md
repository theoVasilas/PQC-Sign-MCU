# Βιβλιοθήκες για PQC

Ανάκτηση: 11/12/2026. Αναγνωριστικό συνομιλίας: `6a54ff37-2dd0-83eb-b127-22c8cb3c7a34`.

Ιστορική πηγή, όχι τρέχουσες οδηγίες ή επαληθευμένη βιβλιογραφία. Διατηρούνται τα διαθέσιμα κείμενα χρήστη/assistant σε χρονολογική σειρά. Εσωτερική συλλογιστική, tool logs και προσωπικό υλικό άλλων συνομιλιών δεν εξάγονται. Συνημμένα και ορισμένες παραπομπές μηνυμάτων δεν έχουν διαθέσιμο περιεχόμενο. Τα παραδείγματα εξόδου και οι προτάσεις assistant δεν είναι αποτελέσματα πειραμάτων.

## 2026-07-13T15:08:40.717Z — 6920af44-e72c-40a6-949a-bc22dcfd41ec

### Χρήστης

Θα ξεκινησω την διπλοματικη μου εργασια .. αρχικα πρεπει να δω ποια βιβλιοθηκη θα χρησημοποιησω 
https://github.com/pqclean/PQCleanhttps://github.com/open-quantum-safe/liboqs

### Assistant — ιστορική απάντηση

::chatgpt-content-reference{index="19" source_message_id="b5924638-6d56-4866-a817-eae0000cb997"}

## 2026-07-13T15:11:51.477Z — 3402e9d9-e9ad-4197-bb45-7f18eabcb0a0

### Χρήστης

αυτο einai to readme της βιβλιοθηκης βοηθημε να το διαβασω και να βρω σημαστικα στειχεια που αναφερειε

[User attached 1 file; file contents were not included]

### Assistant — ιστορική απάντηση

::chatgpt-content-reference{index="6" source_message_id="8555d171-0bc7-4e9c-ac5a-f11725922d0e"}

## 2026-07-13T15:14:41.940Z — 7b5f9ae4-f3f6-4a9a-8f72-0c944edaa93c

### Χρήστης

αρα θ αηταν καλυτερο να δω το PQ Code Package?  το pqm4 το εχω δει και σε αλλα παπερ ... θα χρειαστει να το χρησημοποιησω ?

### Assistant — ιστορική απάντηση

::chatgpt-content-reference{index="0" source_message_id="b3eac7ab-a6dc-4031-bef5-441160211a34"}

## 2026-07-14T11:31:26.266Z — c8cd0002-905e-43f5-a999-a6b5dcacf680

### Χρήστης

STM32 θα χρησημοποιησω μονο

### Assistant — ιστορική απάντηση

Αυτό αλλάζει αρκετά τα δεδομένα. Αν τελικά η **μόνη πλατφόρμα είναι STM32**, τότε θα σχεδιάσουμε τη διπλωματική διαφορετικά.

## Τότε το βασικό ερώτημα είναι:

**Θέλεις να κάνεις μια "καθαρή" υλοποίηση πάνω στο STM32CubeIDE ή να χρησιμοποιήσεις ένα framework όπως το pqm4;**

---

## Επιλογή 1: PQClean + STM32CubeIDE ⭐ (Αυτή θα πρότεινα αρχικά)

Αυτή είναι η πιο απλή και πιο ελεγχόμενη προσέγγιση.

Θα κάνεις:

```
STM32CubeIDE
        │
        │
   PQClean source
        │
        │
crypto_sign_keypair()
crypto_sign_signature()
crypto_sign_verify()
        │
        │
Μετρήσεις
```

Εσύ θα μετράς:

- χρόνο εκτέλεσης (`HAL_GetTick()` ή καλύτερα DWT Cycle Counter)
- CPU cycles
- RAM
- Flash
- Stack
- κατανάλωση (INA219)

### Πλεονεκτήματα

✔ Έχεις πλήρη έλεγχο του κώδικα.

✔ Μαθαίνεις πραγματικά πώς δουλεύει.

✔ Είναι πιο εύκολο να εξηγήσεις τη μεθοδολογία στη διπλωματική.

---

## Επιλογή 2: pqm4

Το pqm4 είναι κάτι διαφορετικό.

Δεν είναι βιβλιοθήκη αλγορίθμων.

Είναι **framework benchmarking**.

Παρέχει ήδη:

- μέτρηση cycles
- stack usage
- benchmarking
- scripts
- έτοιμη δομή πειραμάτων

Γι' αυτό σχεδόν όλα τα papers σε Cortex-M γράφουν:

> "We benchmarked using pqm4."

---

## Το πρόβλημα του pqm4

Θα χρειαστεί να μάθεις:

- τη δομή του framework
- τα scripts
- τον τρόπο compilation
- πώς ενσωματώνεται ο δικός σου αλγόριθμος
- πώς γίνονται οι μετρήσεις

Δηλαδή θα αφιερώσεις αρκετές ημέρες μόνο για να μάθεις το εργαλείο.

---

# Επειδή θυμάμαι τι θέλει η καθηγήτριά σου

Μου είχες πει ότι ο στόχος είναι περίπου:

> **να αξιολογήσεις την απόδοση PQC αλγορίθμων σε STM32**

όχι

> **να αναπτύξεις νέο framework benchmarking.**

Για αυτό θεωρώ ότι **το pqm4 δεν είναι απαραίτητο από την πρώτη μέρα**.

---

# Εγώ θα ακολουθούσα αυτή τη σειρά

### Βήμα 1

Μελέτη του PQClean.

Να καταλάβεις:

- τη δομή των φακέλων
- το API
- τι χρειάζεται για compile

---

### Βήμα 2

Να τρέξεις έναν αλγόριθμο (π.χ. **ML-DSA-44 / Dilithium2**) στο STM32.

---

### Βήμα 3

Να πάρεις:

- χρόνο
- κύκλους CPU
- RAM
- Flash

---

### Βήμα 4

Μόνο τότε να δεις το pqm4.

Τότε θα ξέρεις ήδη τι κάνει και θα μπορείς να αποφασίσεις:

> "Αξίζει να μεταφέρω τον κώδικά μου στο pqm4 για πιο τυποποιημένες μετρήσεις;"

---

## Μια ακόμη σκέψη

Από τα papers που έχουμε δει μαζί, πολλά χρησιμοποιούν το **pqm4** μόνο ως **εργαλείο benchmarking**, όχι ως τη βάση της εφαρμογής τους. Άλλοι ερευνητές ενσωματώνουν απευθείας τον κώδικα του **PQClean** στο firmware τους και χρησιμοποιούν το pqm4 μόνο για να συγκρίνουν αποτελέσματα ή να επαληθεύσουν τις μετρήσεις.

### Αυτό που θα πρότεινα να κάνουμε μαζί

Να οργανώσουμε τη διπλωματική σε στάδια:

1. **Επιλογή βιβλιοθήκης** (PQClean, PQ Code Package, liboqs) και αιτιολόγηση.
2. **Επιλογή STM32 πλακέτας και εργαλείων ανάπτυξης.**
3. **Μελέτη του API του PQClean** (key generation, sign, verify).
4. **Μεταφορά ενός αλγορίθμου στο STM32CubeIDE.**
5. **Μετρήσεις απόδοσης** (χρόνος, cycles, RAM, Flash, κατανάλωση).
6. **Σύγκριση με τη βιβλιογραφία**, όπου πολλά αποτελέσματα προέρχονται από το pqm4.

Νομίζω ότι αυτή η πορεία είναι πιο ασφαλής και θα σε οδηγήσει σταδιακά από τη θεωρία στην υλοποίηση, χωρίς να μπλέξεις εξαρχής με ένα αρκετά πολύπλοκο framework.

## 2026-07-14T11:58:12.264Z — af6b4f7d-5387-45f4-8fce-97a2ab00363e

### Χρήστης

liboqs is for linux systems ?? i cant use it in arm cortex MCU ?

### Assistant — ιστορική απάντηση

Short answer: **Yes, mostly.** But there are some important nuances.

## What is liboqs designed for?

The **liboqs** project is primarily designed as a **portable C library** for Post-Quantum Cryptography that targets:

- Linux
- macOS
- Windows
- x86 and ARM-A processors
- Servers and desktop systems
- Integration with OpenSSL, OpenSSH, mbedTLS, etc.

Its main goal is **application and protocol integration**, not bare-metal microcontrollers.

---

## Can it run on an ARM Cortex-M MCU?

### In theory: **Yes**

It is written in C, so parts of it **can be ported**.

### In practice: **It's difficult**

ARM Cortex-M (STM32) has several limitations:

- Very limited RAM (often 128–1024 KB)
- Limited Flash
- No operating system (usually bare metal or FreeRTOS)
- Different toolchain and startup code
- Some liboqs components assume a more desktop-like environment

liboqs also includes:

- many algorithms
- abstraction layers
- runtime selection of algorithms
- testing framework
- benchmarking framework

All of this makes it much heavier than simply compiling one algorithm from PQClean.

---

## Why do papers on STM32 rarely use liboqs?

Because they usually want to measure **only the algorithm itself**, not the library overhead.

Instead they use:

```
PQClean
      ↓
STM32 firmware
      ↓
measure:
    cycles
    RAM
    Flash
    energy
```

or

```
pqm4
      ↓
STM32
      ↓
benchmark
```

---

## Where is liboqs commonly used?

Typical architecture:

```
Linux PC
      │
OpenSSL
      │
liboqs
      │
ML-KEM
ML-DSA
SLH-DSA
```

or

```
Raspberry Pi
Ubuntu
liboqs
```

or

```
Server
OpenSSL + liboqs
TLS
```

---

# For your STM32 thesis

Since your goal is:

- STM32 Cortex-M
- Measure execution time
- Measure RAM
- Measure Flash
- Measure energy

I would **not** start with liboqs.

I would start with **PQClean** (or investigate whether the newer **PQ Code Package** already provides the algorithms you need in a similarly portable form).

---

## One thing I would like us to investigate

Before you write any code, I think we should answer one question:

> **What implementation did the papers you are comparing against actually use?**

Many STM32 papers say things like:

- PQClean implementation
- pqm4 implementation
- NIST reference implementation
- optimized implementation

If your implementation source matches theirs, your benchmarking will be much more comparable.

I think that's worth checking first, because it can save you a lot of work later and make your comparisons in the thesis much stronger.

## 2026-07-14T12:02:44.530Z — 222e511f-2ca5-4b50-8b35-67c12139195d

### Χρήστης

Falcon is fron PQClean but the SLH-DSA and ML-DSA	Standardized by NIST	is from https://github.com/pq-code-packageand its is actively@Web search  maintained

### Assistant — ιστορική απάντηση

Ναι, αυτό που παρατήρησες είναι πολύ σημαντικό και δείχνει ότι ήδη αρχίζεις να βλέπεις πώς εξελίσσεται το οικοσύστημα PQC.

Η εικόνα σήμερα είναι περίπου η εξής:

| Αλγόριθμος | Προτεινόμενη υλοποίηση σήμερα |
|------------|-------------------------------|
| **ML-DSA (FIPS 204)** | **PQ Code Package** |
| **SLH-DSA (FIPS 205)** | **PQ Code Package** |
| **FN-DSA / Falcon (FIPS 206)** | **Thomas Pornin's implementation** (μέχρι να ενσωματωθεί στο PQ Code Package) |
| **ML-KEM (FIPS 203)** | **PQ Code Package** |

Αυτό είναι ακριβώς που αναφέρει πλέον και το README του PQClean: για τα **τυποποιημένα** σχήματα προτείνει το **PQ Code Package**, ενώ για το **Falcon/FN-DSA** παραπέμπει ακόμα στις υλοποιήσεις του Thomas Pornin, επειδή δεν έχει μεταφερθεί πλήρως στο PQCP. :chatgpt-content-reference{index="0"}

### Αυτό σημαίνει κάτι πολύ ενδιαφέρον για τη διπλωματική σου

Αν σκοπεύεις να αξιολογήσεις:

- **ML-DSA**
- **SLH-DSA**
- **FN-DSA (Falcon)**

τότε πιθανόν **δεν θα χρησιμοποιήσεις μία μόνο βιβλιοθήκη**.

Πιο πιθανό είναι να έχεις:

```
ML-DSA  ---> PQ Code Package

SLH-DSA ---> PQ Code Package

FN-DSA  ---> Thomas Pornin implementation
```

Αυτό δεν είναι πρόβλημα. Μάλιστα, είναι πιο κοντά στη σημερινή κατάσταση του οικοσυστήματος.

---

### Και το liboqs τι κάνει;

Αυτό είναι επίσης ενδιαφέρον.

Οι νεότερες εκδόσεις του **liboqs** έχουν ήδη αρχίσει να αλλάζουν τις πηγές των αλγορίθμων:

- **ML-DSA → pq-code-package/mldsa-native**
- **SLH-DSA → pq-code-package/slhdsa-c**
- **Falcon → ακόμα από PQClean (προς το παρόν)** :chatgpt-content-reference{index="1"}

Άρα ακόμη και το ίδιο το liboqs μεταβαίνει σταδιακά από το PQClean στο PQ Code Package.

---

## Αυτό που θα πρότεινα να κάνουμε

Επειδή η διπλωματική σου θα βασιστεί αποκλειστικά σε **STM32**, θα ήταν καλύτερο να **μην αποφασίσουμε από συνήθεια**, αλλά να επιλέξουμε με τεχνικά κριτήρια.

Να συγκρίνουμε για κάθε αλγόριθμο:

1. **PQ Code Package**
   - Πόσο εύκολα γίνεται compile με ARM GCC;
   - Έχει εξαρτήσεις;
   - Χρησιμοποιεί dynamic memory;
   - Είναι κατάλληλο για bare-metal STM32;

2. **Thomas Pornin FN-DSA**
   - Είναι φορητό;
   - Έχει απαιτήσεις σε floating point;
   - Μπορεί να τρέξει στον STM32H753 που σκέφτεσαι;

3. **pqm4**
   - Μπορεί να χρησιμοποιήσει αυτές τις ίδιες υλοποιήσεις για benchmarking ή χρειάζεται προσαρμοσμένες εκδόσεις;

Αυτό θα μας επιτρέψει να επιλέξουμε όχι απλώς τη "σωστή" βιβλιοθήκη, αλλά τη **σωστή υλοποίηση για ARM Cortex-M**, που είναι τελικά ο στόχος της εργασίας σου.

## 2026-07-14T12:06:39.573Z — a7808388-41e2-43cb-844b-180b0281525c

### Χρήστης

αυτο εινια το readme της liboqs .. διαβασε και δες τα σημαντηκα για ενμενα

[User attached 1 file; file contents were not included]

### Assistant — ιστορική απάντηση

Το διάβασα προσεκτικά. fileciteturn1file0

Και μπορώ να σου πω ότι, **για έναν ερευνητή που δουλεύει σε STM32 Cortex-M**, το README της **liboqs** λέει κάτι αρκετά διαφορετικό από το README του PQClean.

Ας κρατήσουμε μόνο όσα σε ενδιαφέρουν πραγματικά.

---

# 1. Ποιος είναι ο σκοπός της liboqs;

Το README ξεκινάει με:

> **liboqs provides**
>
> - a collection of implementations
> - a common API
> - a test harness
> - benchmarking routines fileciteturn1file0

Δηλαδή η liboqs είναι:

✔ μία **ενιαία βιβλιοθήκη**

✔ με κοινό API

✔ με benchmark tools

✔ με test programs

Αυτό είναι τελείως διαφορετικό από το PQClean.

PQClean:

```
source code
```

liboqs:

```
complete library
```

---

# 2. Ο πραγματικός στόχος της liboqs

Το README το λέει ξεκάθαρα:

> integrates into TLS, X.509, S/MIME μέσω OpenSSL Provider fileciteturn1file0

Άρα η liboqs υπάρχει κυρίως για να μπορεί κάποιος να κάνει

```
OpenSSL
↓

TLS

↓

ML-DSA
```

ή

```
OpenSSH

↓

PQC authentication
```

Δεν γράφτηκε με στόχο ένα STM32.

---

# 3. Το σημαντικότερο εύρημα

Εδώ είναι το πιο ενδιαφέρον κομμάτι.

Στον πίνακα των αλγορίθμων φαίνεται από πού παίρνει κάθε implementation.

### ML-KEM

```
Primary implementation

pq-code-package/mlkem-native
```

---

### ML-DSA

```
Primary implementation

pq-code-package/mldsa-native
```

---

### SLH-DSA

```
Primary implementation

pq-code-package/slhdsa-c
```

---

### Falcon

```
Primary implementation

PQClean
```

fileciteturn1file0

---

Αυτό σημαίνει κάτι πολύ σημαντικό.

Η ίδια η liboqs πλέον κάνει αυτό που συζητούσαμε.

Δηλαδή:

```
ML-KEM
↓

PQ Code Package

-------------------

ML-DSA
↓

PQ Code Package

-------------------

SLH-DSA
↓

PQ Code Package

-------------------

Falcon
↓

PQClean
```

Άρα η liboqs **δεν αναπτύσσει δικές της υλοποιήσεις**.

Ενσωματώνει αυτές που θεωρεί καλύτερες.

---

# 4. Υπάρχει υποστήριξη για STM32;

Εδώ είναι που με ενδιαφέρει περισσότερο.

Το README αναφέρει:

```
Platform limitations
```

και λέει

> not all algorithms are equally well supported on all platforms. fileciteturn1file0

Δηλαδή δεν υπόσχεται ότι όλα δουλεύουν σε Cortex-M.

---

Μετά βλέπουμε το Quickstart.

Οι οδηγίες είναι

```
Ubuntu

apt install ...

cmake

ninja

OpenSSL
```

fileciteturn1file0

Αυτό είναι ξεκάθαρα desktop/server workflow.

Δεν υπάρχει ούτε μία αναφορά σε

- STM32CubeIDE
- Cortex-M
- bare metal
- FreeRTOS

---

# 5. Cross compilation

Υπάρχει μία παράγραφος

```
Cross compilation
```

που λέει ότι μπορείς να κάνεις cross compile. fileciteturn1file0

Αυτό όμως **δεν σημαίνει** ότι υποστηρίζεται STM32.

Cross compile μπορεί να σημαίνει

- Raspberry Pi
- ARM Linux
- Android
- άλλες πλατφόρμες.

Δεν αναφέρεται Cortex-M.

---

# 6. Γιατί δεν θα την επέλεγα για τη διπλωματική σου

Γιατί βλέπω ότι θα φορτωθείς πράγματα που δεν χρειάζεσαι.

Η liboqs περιλαμβάνει

✔ API

✔ wrappers

✔ tests

✔ benchmarks

✔ build system

✔ dozens of algorithms

✔ OpenSSL support

✔ provider

✔ configuration

ενώ εσύ θέλεις

```
STM32

↓

ML-DSA

↓

measure
```

Δεν χρειάζεσαι όλα τα υπόλοιπα.

---

# 7. Ένα πολύ ενδιαφέρον στοιχείο

Το README γράφει

> **WE DO NOT CURRENTLY RECOMMEND RELYING ON THIS LIBRARY IN A PRODUCTION ENVIRONMENT** fileciteturn1file0

Αυτό δείχνει ότι η liboqs είναι κυρίως

- research
- prototyping
- experimentation

και όχι commercial deployment.

---

# Αυτό που θεωρώ ότι είναι το πιο σημαντικό συμπέρασμα

Μετά την ανάγνωση και των δύο README, εγώ θα έκανα το εξής διάγραμμα:

```
                 liboqs
                    │
        ┌───────────┴───────────┐
        │                       │
    ML-DSA                 PQ Code Package
    SLH-DSA                PQ Code Package
    ML-KEM                 PQ Code Package
    Falcon                 PQClean
```

Δηλαδή η **liboqs λειτουργεί ως "ομπρέλα"** που ενοποιεί διαφορετικές υλοποιήσεις κάτω από ένα κοινό API.

---

## Νομίζω ότι το επόμενο βήμα μας δεν είναι πλέον να διαβάσουμε άλλο README.

Θα ήταν πιο χρήσιμο να ανοίξουμε το **README του `pq-code-package/mldsa-native`** (ή του `slhdsa-c`), γιατί εκεί θα δούμε:

- αν είναι πραγματικά portable σε **ARM Cortex-M**,
- αν χρησιμοποιεί `malloc`,
- ποιες εξαρτήσεις έχει,
- πόσο εύκολα μεταφέρεται στο **STM32CubeIDE**.

Αυτό είναι πλέον το κρίσιμο ερώτημα για τη διπλωματική σου.

## 2026-07-14T12:13:39.382Z — 122e4100-8a32-4d3f-9742-34bbfbba4016

### Χρήστης

https://github.com/pq-code-package/slhdsa-c/blob/main/README.md εδω ειναι το slhdsa-c read me

### Assistant — ιστορική απάντηση

Ναι, μπορείς να μου στείλεις το README όπως έκανες με τα άλλα (ή να το ανεβάσεις ως αρχείο), γιατί από το link δεν μπορώ να εγγυηθώ ότι θα δω ακριβώς το περιεχόμενο που βλέπεις εσύ.

Έκανα όμως έναν γρήγορο έλεγχο και βρήκα ήδη μερικά πολύ σημαντικά στοιχεία για το **slhdsa-c**:

- Είναι η **επίσημη portable C υλοποίηση του SLH-DSA (FIPS 205)** που αναπτύσσεται στο πλαίσιο του **PQ Code Package**. :chatgpt-content-reference{index="0"}
- Η **liboqs χρησιμοποιεί ακριβώς αυτή την υλοποίηση** ως primary implementation για το SLH-DSA. fileciteturn1file0
- Ο στόχος του έργου είναι να παρέχει **φορητή C υλοποίηση (portable C)** και όχι αποκλειστικά Linux κώδικα. :chatgpt-content-reference{index="2"}

### Αυτό είναι ιδιαίτερα ενδιαφέρον για τη δική σου διπλωματική

Αν το README επιβεβαιώνει ότι:

- είναι **ISO C90/C99 portable**,
- δεν εξαρτάται από λειτουργικό σύστημα,
- δεν απαιτεί OpenSSL ή POSIX,
- και έχει περιορισμένες εξαρτήσεις,

τότε το **slhdsa-c είναι πολύ πιο κατάλληλος υποψήφιος για STM32** από ό,τι η liboqs.

---

## Αυτό που θέλω να εξετάσουμε στο README

Θα ψάξουμε συγκεκριμένα για:

1. **Build requirements**
   - Χρειάζεται μόνο GCC;
   - Ή απαιτεί CMake, OpenSSL κ.λπ.;

2. **Dependencies**
   - Χρησιμοποιεί `malloc`;
   - Χρησιμοποιεί αρχεία του λειτουργικού;

3. **API**
   - Ποιες είναι οι συναρτήσεις `keygen`, `sign`, `verify`;

4. **Portability**
   - Αναφέρει ARM ή embedded;
   - Αναφέρει C90/C99;

5. **Performance**
   - Υπάρχουν optimized εκδόσεις για ARM Cortex-M;
   - Ή είναι generic reference implementation;

---

### Νομίζω ότι έχουμε πλέον μια αρκετά ξεκάθαρη στρατηγική

Αν όλα πάνε όπως φαίνονται μέχρι τώρα, πιθανότατα η υλοποίηση της διπλωματικής σου θα βασιστεί σε:

- **ML-DSA → pq-code-package/mldsa-native**
- **SLH-DSA → pq-code-package/slhdsa-c**
- **FN-DSA → (προς το παρόν) PQClean ή την επίσημη υλοποίηση του Thomas Pornin**

Αυτό είναι και το μονοπάτι που ακολουθεί πλέον το ίδιο το οικοσύστημα του Open Quantum Safe. fileciteturn1file0

**Στείλε μου τώρα το README του `slhdsa-c` (ως αρχείο ή επικόλλησέ το), και θα το αναλύσουμε γραμμή-γραμμή όπως κάναμε με το PQClean και το liboqs.**

## 2026-07-14T12:47:47.366Z — 834932f4-83e2-4fe7-b3f6-855afddf5ee7

### Χρήστης

[User attached 1 file; file contents were not included]

### Assistant — ιστορική απάντηση

Αυτό το README είναι **πολύ πιο ενθαρρυντικό για τη διπλωματική σου** από ό,τι της liboqs. Μάλιστα, υπάρχουν αρκετά σημεία που δείχνουν ότι οι δημιουργοί είχαν στο μυαλό τους φορητές (portable) υλοποιήσεις και όχι μόνο Linux. fileciteturn2file0

Ας δούμε τα πιο σημαντικά.

---

# 1. Portable C90 implementation ⭐⭐⭐⭐⭐

Η πρώτη κιόλας πρόταση λέει:

> **A portable C90 implementation of SLH-DSA** fileciteturn2file0

Αυτό είναι ίσως το πιο σημαντικό σημείο.

**Portable C90 σημαίνει:**

- ANSI C
- όχι Linux API
- όχι POSIX
- όχι OpenSSL
- όχι λειτουργικό σύστημα

Για STM32 αυτό είναι ακριβώς αυτό που θέλεις.

---

# 2. Self-contained implementation ⭐⭐⭐⭐⭐

Το README αναφέρει:

> **Self-contained implementation without external dependencies. Can be easily included into applications.** fileciteturn2file0

Αυτό είναι εξαιρετικό.

Σε αντίθεση με τη liboqs, εδώ δεν χρειάζεσαι:

- OpenSSL
- liboqs
- wrappers
- providers

Απλώς αντιγράφεις τα αρχεία στο project.

Αυτό θυμίζει πάρα πολύ τη φιλοσοφία του PQClean.

---

# 3. Δεν χρειάζεται εξωτερικές βιβλιοθήκες

Αργότερα γράφει:

> **has no external library dependencies** fileciteturn2file0

Για embedded αυτό είναι τεράστιο πλεονέκτημα.

Δεν θα κυνηγάς dependencies όταν κάνεις compile στο STM32CubeIDE.

---

# 4. Περιλαμβάνει τις hash συναρτήσεις

Βλέπεις στον φάκελο:

```
sha2_256.c
sha2_512.c
sha3_api.c
sha3_f1600.c
```

fileciteturn2file0

Αυτό σημαίνει ότι η βιβλιοθήκη φέρνει μαζί της τις απαραίτητες υλοποιήσεις SHA-2 και SHA-3.

Δεν χρειάζεται να ψάξεις αλλού.

---

# 5. API

Το README λέει:

```
External applications should include

slh_dsa.h
```

fileciteturn2file0

Αυτό είναι πολύ καλό.

Σημαίνει ότι πιθανότατα όλο το δημόσιο API είναι συγκεντρωμένο σε ένα header.

Για το STM32 θα κάνεις κάτι σαν:

```c
#include "slh_dsa.h"
```

και θα χρησιμοποιείς τις συναρτήσεις του.

---

# 6. Η δομή του project είναι πολύ καθαρή

```
slh_dsa.c
slh_dsa.h
```

είναι ο πυρήνας.

Τα υπόλοιπα είναι:

- SHA
- parameter sets
- prehash
- tests

Αυτό σημαίνει ότι η μεταφορά στο CubeIDE θα είναι αρκετά εύκολη.

---

# 7. Υποστηρίζει όλα τα parameter sets

Το README λέει:

> Supports all 12 parameter sets in FIPS 205

fileciteturn2file0

Άρα δεν χρειάζεται να αλλάζεις έκδοση της βιβλιοθήκης.

Απλώς επιλέγεις ποιο parameter set θέλεις.

---

# 8. Οι υπογραφές είναι τεράστιες

Κοίτα λίγο αυτόν τον πίνακα.

| Parameter | Signature |
|------------|----------:|
| 128s | 7.8 KB |
| 128f | 17 KB |
| 192f | 35 KB |
| 256f | 49 KB |

fileciteturn2file0

Αυτό είναι πολύ σημαντικό.

Θυμάσαι που συζητούσαμε ότι:

> **SLH-DSA έχει πολύ μεγάλες υπογραφές;**

Εδώ φαίνεται ξεκάθαρα.

Η μεγαλύτερη υπογραφή είναι σχεδόν **50 KB**.

Αυτό μόνο του αποτελεί πολύ ενδιαφέρον αντικείμενο αξιολόγησης σε STM32.

---

# 9. Δεν είναι ακόμη production ready

Το README γράφει

> **work in progress**

και

> **not recommended for production**

fileciteturn2file0

Αυτό δεν σε επηρεάζει ιδιαίτερα.

Η διπλωματική είναι ερευνητική.

---

# 10. Linux build ≠ Linux library

Εδώ είναι ένα σημείο που πολλοί μπερδεύονται.

Το README δείχνει:

```
make

gcc
```

fileciteturn2file0

Αυτό **δεν σημαίνει** ότι η βιβλιοθήκη είναι μόνο για Linux.

Σημαίνει απλώς ότι οι προγραμματιστές χρησιμοποιούν Linux για να δοκιμάζουν τον κώδικά τους.

Ο ίδιος C κώδικας μπορεί να μεταγλωττιστεί και με το **arm-none-eabi-gcc** του STM32CubeIDE.

---

# Η μεγαλύτερη διαφορά που βλέπω σε σχέση με τα άλλα δύο projects

## PQClean

Σου δίνει πολλές διαφορετικές υλοποιήσεις.

---

## liboqs

Σου δίνει μία μεγάλη βιβλιοθήκη.

---

## slhdsa-c

Σου δίνει **μία portable implementation έτοιμη να ενσωματωθεί σε εφαρμογές**.

Για STM32 αυτό είναι μάλλον η καλύτερη φιλοσοφία.

---

# Το συμπέρασμα που αρχίζει να διαμορφώνεται

Με βάση όσα έχουμε διαβάσει μέχρι τώρα, αν σήμερα ξεκινούσα τη δική σου διπλωματική, θα επέλεγα ως αφετηρία:

| Αλγόριθμος | Υλοποίηση που θα χρησιμοποιούσα | Γιατί |
|------------|--------------------------------|--------|
| **ML-DSA (FIPS 204)** | **pq-code-package/mldsa-native** | Επίσημη, ενεργά συντηρούμενη, portable C |
| **SLH-DSA (FIPS 205)** | **pq-code-package/slhdsa-c** | Self-contained, χωρίς εξαρτήσεις, portable C90 |
| **FN-DSA (FIPS 206)** | **Thomas Pornin FN-DSA** (ή προσωρινά PQClean) | Δεν υπάρχει ακόμη αντίστοιχη υλοποίηση στο PQ Code Package |

Αυτό ευθυγραμμίζεται και με την κατεύθυνση που έχει πάρει το ίδιο το οικοσύστημα **Open Quantum Safe**, το οποίο έχει ήδη υιοθετήσει τις υλοποιήσεις του PQ Code Package για τα τυποποιημένα ML-DSA και SLH-DSA, ενώ για το Falcon εξακολουθεί να βασίζεται στο PQClean.

## 2026-10-14T18:50:06.220Z — bbb219eb-60e0-4835-bc66-e444390b817a

### Χρήστης

now im in the fase of operating the stm32 .. help me make it upload code from the vscode to my doard

### Assistant — ιστορική απάντηση

Let's set up your **STM32 development environment in VS Code** so you can write C code, compile it, upload it to your STM32, and debug it.

Since your thesis involves benchmarking PQC algorithms, I recommend using **STM32CubeMX + ARM GCC + VS Code + ST-LINK**\. This will also give us control over compiler optimizations and memory usage later.

## 1\. How the development process works

**VS Code**

Write your C code

**ARM GCC + CMake**

Compile into a .elf / .bin file

**ST-LINK + STM32CubeProgrammer**

Flash firmware over SWD

**STM32**

Execute your firmware

## 2\. Install the required tools

On your Windows computer, you'll need\:

| Tool | Purpose |
|--------|--------|
| urlVS Codehttps://code.visualstudio.com/ | Code editor |
| urlSTM32 VS Code Extensionhttps://marketplace.visualstudio.com/items?itemName=stmicroelectronics.stm32-vscode-extension | STM32 development integration |
| urlSTM32CubeMXhttps://www.st.com/en/development-tools/stm32cubemx.html | Generate initialization code and configure peripherals |
| urlSTM32CubeCLThttps://www.st.com/en/development-tools/stm32cubeclt.html | ARM toolchain, CMake and debugging tools |
| urlSTM32CubeProgrammerhttps://www.st.com/en/development-tools/stm32cubeprog.html | Flash and verify firmware |

The STM32 extension can help you configure and build STM32 projects directly in VS Code.

**Important\:** Since you've previously used VS Code with WSL Ubuntu, I recommend starting with **VS Code running locally on Windows**, not a Remote-WSL window. This avoids additional USB/ST-LINK passthrough configuration.

## 3\. First project: Blink an LED

Our first objective is to upload a simple program that blinks an LED. This confirms that the compiler, debugger, USB connection, and board are working.

image_group{"query":["STM32 Nucleo development board ST LINK USB connector green user LED close up"],"aspect_ratio":"4:3","layout":"carousel","num_per_query":1}

**What we'll test**

Connect the board using the ST-LINK USB connector, build the firmware, flash it, and check that its user LED blinks every 500 ms.

Once CubeMX has configured the correct LED pin as a GPIO output, the code inside your `while (1)` loop will look like\:

```c

while (1)
{
    HAL_GPIO_TogglePin(LD2_GPIO_Port, LD2_Pin);
    HAL_Delay(500);
}
```

`LD2_GPIO_Port` and `LD2_Pin` are example names used on some Nucleo boards. We'll replace them with the actual LED pin definitions for your hardware.

## 4\. Before we configure VS Code

I need one important detail because **different STM32 boards have different flashing connections, memory sizes, and debug configurations**\.

What exact STM32 board do you have?

[Input placeholder: e\.g\. NUCLEO\-F446RE, STM32H753ZI, STM32F407] (Current value unavailable.)

You can find the model printed on the board or MCU.

How will you program it?

Built-in ST-LINK (Nucleo / Discovery)

External ST-LINK programmer

I'm not sure

What have you installed so far?

Only VS Code

VS Code and some STM32 tools

All the STM32 tools

[Continue with my board]

Once we have the board model, we'll configure the correct target and get your **first C program running on the physical STM32**, before integrating Falcon, ML-DSA, and SLH-DSA.



# Ανάλυση stack και μνήμης ανά αλγόριθμο

Ημερομηνία επιθεώρησης: 11/12/2026. Πλακέτα: NUCLEO-H753ZI. Όλες οι τιμές είναι **bytes**, εκτός αν αναφέρεται KiB (1024 bytes).

## Μέθοδος και τι αποδεικνύουν οι αριθμοί

Η επιλογή GCC -fstack-usage παράγει αρχεία .su. Κάθε γραμμή δίνει το frame μίας συνάρτησης στο συγκεκριμένο build. Η ένδειξη static σημαίνει στατικά υπολογισμένο frame, όχι μεταβλητή static της C. Αυτά δεν είναι runtime peak stack.

Για όλο το stack χρειάζονται οι ταυτόχρονα ενεργές κλήσεις: main → pqc_test → API wrapper → εσωτερική συνάρτηση → βοηθητικές/hash/RNG κλήσεις, καθώς και τυχόν interrupts και register stacking. Δεν προσθέτουμε τα frames keygen + sign + verify μεταξύ τους, επειδή οι λειτουργίες εκτελούνται διαδοχικά. Δεν έχει ολοκληρωθεί call-graph bound ή runtime high-water-mark measurement.

Ο linker ορίζει _Min_Stack_Size=0x18000=98304 bytes (96 KiB), _Min_Heap_Size=0x200 και stack στη DTCMRAM των 128 KiB. Αυτή είναι δέσμευση/έλεγχος linker, όχι hardware όριο που εμποδίζει υπερχείλιση. Το επιτυχημένο linking δεν πιστοποιεί ότι επαρκεί το runtime stack.

## Frames λειτουργιών — Debug / -O0 -g3

Η στήλη sign αφορά crypto_sign_signature_ctx και η verify τη crypto_sign_verify_ctx για ML-DSA. Οι no-context wrappers προσθέτουν επιπλέον frames (40 bytes στα διαθέσιμα .su). Το keygen αφορά crypto_sign_keypair. Οι διαμορφώσεις χρησιμοποιούν -mcpu=cortex-m7, -mfpu=fpv5-d16, -mfloat-abi=hard, -fstack-usage.

| Παραλλαγή | Keygen frame | Sign frame | Verify frame | Κατάσταση stack / τεκμηρίου |
|---|---:|---:|---:|---|
| ml-dsa-44 | 37104 | 50552 | 34760 | Παλιό test build· χρήστης ανέφερε λειτουργία· peak άγνωστο |
| ml-dsa-65 | 59632 | 78200 | 56296 | Νέο preset· χρήστης ανέφερε λειτουργία· peak άγνωστο |
| ml-dsa-87 | 96496 | 121208 | 91400 | Sign frame > 98304· η τρέχουσα δέσμευση δεν επαρκεί |
| falcon-512 | — | — | — | Δεν βρέθηκε αντίστοιχο MCU .su· εκκρεμεί |
| falcon-1024 | — | — | — | Δεν βρέθηκε αντίστοιχο MCU .su· εκκρεμεί |
| falcon-padded-512 | — | — | — | Δεν βρέθηκε αντίστοιχο MCU .su· εκκρεμεί |
| falcon-padded-1024 | — | — | — | Δεν βρέθηκε αντίστοιχο MCU .su· εκκρεμεί |
| sphincs-sha2-128f-simple | — | — | — | Δεν βρέθηκε αντίστοιχο MCU .su· εκκρεμεί |
| sphincs-sha2-128s-simple | — | — | — | Δεν βρέθηκε αντίστοιχο MCU .su· εκκρεμεί |
| sphincs-sha2-192f-simple | — | — | — | Δεν βρέθηκε αντίστοιχο MCU .su· εκκρεμεί |
| sphincs-sha2-192s-simple | — | — | — | Δεν βρέθηκε αντίστοιχο MCU .su· εκκρεμεί |
| sphincs-sha2-256f-simple | — | — | — | Δεν βρέθηκε αντίστοιχο MCU .su· εκκρεμεί |
| sphincs-sha2-256s-simple | — | — | — | Δεν βρέθηκε αντίστοιχο MCU .su· εκκρεμεί |
| sphincs-shake-128f-simple | — | — | — | Δεν βρέθηκε αντίστοιχο MCU .su· εκκρεμεί |
| sphincs-shake-128s-simple | — | — | — | Δεν βρέθηκε αντίστοιχο MCU .su· εκκρεμεί |
| sphincs-shake-192f-simple | — | — | — | Δεν βρέθηκε αντίστοιχο MCU .su· εκκρεμεί |
| sphincs-shake-192s-simple | — | — | — | Δεν βρέθηκε αντίστοιχο MCU .su· εκκρεμεί |
| sphincs-shake-256f-simple | — | — | — | Δεν βρέθηκε αντίστοιχο MCU .su· εκκρεμεί |
| sphincs-shake-256s-simple | — | — | — | Δεν βρέθηκε αντίστοιχο MCU .su· εκκρεμεί |

Το «—» σημαίνει μη διαθέσιμο στοιχείο, όχι μηδενική απαίτηση. Για **Release δεν βρέθηκαν αντίστοιχα MCU .su για καμία από τις 19 παραλλαγές** στην παρούσα επιθεώρηση. Δεν μεταφέρουμε αριθμούς Debug στο Release ή από έναν αλγόριθμο σε άλλον.

### Προέλευση

- ML-DSA-44: STM32_VSCODE_TEST/build/Debug, PQC/ml-dsa-44/sign.c.su. Είναι τεκμήριο του αρχικού test project, όχι του σημερινού ml-dsa-44-debug preset. Η μεταφορά δεν πιστοποιεί αμετάβλητο build/revision.
- ML-DSA-65: firmware/nucleo-h753zi/build/ml-dsa-65-debug, κάτω από τον generated φάκελο CMakeFiles/.../crypto_sign/ml-dsa-65/clean/sign.c.su.
- ML-DSA-87: firmware/nucleo-h753zi/build/ml-dsa-87-debug, αντίστοιχο .../ml-dsa-87/clean/sign.c.su.
- Τα compile_commands.json επιβεβαιώνουν τα -O0 -g3 και το MCU target των διαθέσιμων στοιχείων. Η διαδρομή compiler δείχνει bundle 14.3.1+st.2· δεν εκτελέστηκε gcc --version.
- [Manifest με διαδρομές, SHA-256 και compile commands](evidence/stack/manifest.json).
- [Snapshot ML-DSA-44](evidence/stack/legacy-ml-dsa-44-debug.su.txt).
- [Snapshot ML-DSA-65](evidence/stack/ml-dsa-65-debug.su.txt).
- [Snapshot ML-DSA-87](evidence/stack/ml-dsa-87-debug.su.txt).

Τα snapshots διατηρούνται ώστε ο καθαρισμός του build να μη διαγράψει την πηγή των αριθμών. Τα hashes ταυτοποιούν τα συγκεκριμένα .su· δεν είναι hashes firmware ή απόδειξη ότι το ELF ταυτίζεται με κάποιο Git revision.

## Ερμηνεία των ML-DSA αποτελεσμάτων

- ML-DSA-44: το μεγαλύτερο από τα τρία κύρια frames είναι 50552 bytes. Βρίσκεται κάτω από τη δέσμευση, αλλά αυτό μόνο του δεν ορίζει το συνολικό peak. Υπάρχει αναφορά επιτυχούς λειτουργικής δοκιμής.
- ML-DSA-65: sign frame 78200 bytes, δηλαδή 20104 bytes κάτω από τα 98304 πριν συνυπολογιστούν άλλες ενεργές κλήσεις. Υπάρχει αναφορά επιτυχούς λειτουργίας από τον χρήστη, όχι μέτρηση περιθωρίου stack.
- ML-DSA-87: sign frame 121208 bytes, δηλαδή **22904 bytes πάνω από τη δέσμευση**, πριν τους callees. Το keygen frame 96496 αφήνει μόνο 1808 bytes ως προς τη δέσμευση για τα υπόλοιπα frames. Δεν προτείνεται εκτέλεση της τρέχουσας εικόνας με την υπάρχουσα διάταξη.

Οι αναφορές linker που παρέθεσε ο χρήστης στην τρέχουσα συνομιλία ήταν:

| Build | DTCMRAM used | Flash used | Έκβαση |
|---|---:|---:|---|
| ML-DSA-65 / Debug | 108816 | 59852 | Build επιτυχές, λειτουργία αναφέρθηκε από χρήστη |
| ML-DSA-87 / Debug | 111640 | 60564 | Build επιτυχές, runtime μη επιβεβαιωμένο λόγω stack |

Η DTCMRAM used περιλαμβάνει τη δέσμευση των 98304 bytes· δεν αποτελεί measured stack peak ή απλώς μέγεθος στατικών μεταβλητών.

## Στατικοί πίνακες της pqc_test — και οι 19 παραλλαγές

Η σημερινή pqc_test δηλώνει static public_key, secret_key και signature. Οι παρακάτω τιμές διαβάστηκαν από το api.h κάθε διαθέσιμης clean υλοποίησης. Είναι **χωρητικότητες στατικών buffers**, όχι stack frames ή συνολικό RAM usage. Δεν αποτελούν μετρημένο πραγματικό μήκος κάθε υπογραφής (ιδίως Falcon).

| Παραλλαγή | Public key | Secret key | Signature capacity | Σύνολο τριών static buffers |
|---|---:|---:|---:|---:|
| ml-dsa-44 | 1312 | 2560 | 2420 | 6292 |
| ml-dsa-65 | 1952 | 4032 | 3309 | 9293 |
| ml-dsa-87 | 2592 | 4896 | 4627 | 12115 |
| falcon-512 | 897 | 1281 | 752 | 2930 |
| falcon-1024 | 1793 | 2305 | 1462 | 5560 |
| falcon-padded-512 | 897 | 1281 | 666 | 2844 |
| falcon-padded-1024 | 1793 | 2305 | 1280 | 5378 |
| sphincs-sha2-128f-simple | 32 | 64 | 17088 | 17184 |
| sphincs-sha2-128s-simple | 32 | 64 | 7856 | 7952 |
| sphincs-sha2-192f-simple | 48 | 96 | 35664 | 35808 |
| sphincs-sha2-192s-simple | 48 | 96 | 16224 | 16368 |
| sphincs-sha2-256f-simple | 64 | 128 | 49856 | 50048 |
| sphincs-sha2-256s-simple | 64 | 128 | 29792 | 29984 |
| sphincs-shake-128f-simple | 32 | 64 | 17088 | 17184 |
| sphincs-shake-128s-simple | 32 | 64 | 7856 | 7952 |
| sphincs-shake-192f-simple | 48 | 96 | 35664 | 35808 |
| sphincs-shake-192s-simple | 48 | 96 | 16224 | 16368 |
| sphincs-shake-256f-simple | 64 | 128 | 49856 | 50048 |
| sphincs-shake-256s-simple | 64 | 128 | 29792 | 29984 |

Αυτή η διάκριση έχει πρακτική συνέπεια: στις παραλλαγές SPHINCS+ 192f και 256f, μόνο οι τρεις static πίνακες μαζί με δέσμευση stack 98304 bytes υπερβαίνουν τα 131072 bytes της DTCMRAM. Αυτό προκύπτει από τα μεγέθη api.h και τη σημερινή τοποθέτηση .bss, όχι από εκτέλεση νέου build. Άρα χρειάζεται έλεγχος και των στατικών δεδομένων πριν προστεθεί το πραγματικό stack/heap κάθε σχήματος. Η απλή παρουσία preset δεν εγγυάται ότι θα χωρέσει.

## Προτεινόμενο επόμενο βήμα μνήμης — δεν έχει εφαρμοστεί

Να εξεταστεί η RAM των 512 KiB στο 0x24000000 για μεγαλύτερο stack ή/και δεδομένα. Δεν αρκεί μόνο αλλαγή _estack:

1. Να συμφωνούν _estack, _sstack, _Min_Stack_Size και τα linker sections που δεσμεύουν heap/stack.
2. Να ελεγχθούν startup και αρχική τιμή MSP από το vector table.
3. Να ελεγχθεί η _sbrk στο Core/Src/sysmem.c: σήμερα ξεκινά heap στο _end και θέτει όριο από _estack - _Min_Stack_Size. Αν heap και stack μεταφερθούν σε διαφορετικές, μη συνεχόμενες περιοχές, το όριο χρειάζεται αντίστοιχη προσαρμογή· διαφορετικά μπορεί να επιτραπεί heap πέρα από την πραγματική περιοχή δεδομένων.
4. Να ελεγχθούν MPU/cache και η διαθεσιμότητα της νέας περιοχής κατά το startup.
5. Νέο build ανά preset, εξέταση .map/.su και κατόπιν λειτουργικός έλεγχος από τον χρήστη.
6. Μελλοντική μέτρηση stack high-water mark με μέθοδο που δεν αλλοιώνει το ήδη ενεργό stack και με δηλωμένη πολιτική interrupts.

Οι διαφορετικές περιοχές μνήμης μπορεί να έχουν διαφορετική επίδραση στον χρόνο. Οι τελικές συγκρίσεις χρειάζονται καταγεγραμμένη διάταξη μνήμης. Δεν τροποποιήθηκαν εδώ linker, startup, sysmem ή PQClean και δεν εκτελέστηκε configure/build/run.

## Πώς συμπληρώνεται η αναφορά

Για κάθε νέο build καταγράφουμε algorithm, Debug/Release, compiler/flags, source revision, memory layout, .su snapshot και αποτέλεσμα λειτουργικού ελέγχου. Για όσα δεν έχουν build, η ανάλυση stack παραμένει ρητά εκκρεμής. Το compiler frame, το συνολικό static call-graph bound και το runtime observed peak παρουσιάζονται ως διαφορετικά στοιχεία.


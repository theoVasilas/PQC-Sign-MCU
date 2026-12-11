# Αρχιτεκτονική και τεχνικές αποφάσεις

- **Δηλωμένη απόφαση** — STM32 ως ο μοναδικός στόχος MCU. Το NUCLEO-H753ZI αναφέρεται στον προηγούμενο σχεδιασμό. Επιβεβαίωσε board ID και toolchain πριν οριστικοποιήσεις τη μεθοδολογία.
- **Αναφερθείσα επιλογή κώδικα** — PQClean `clean` για Falcon. Για Falcon-1024 χρησιμοποίησε τα αντίστοιχα ονόματα API και μεγέθη buffer από το δικό του `api.h`.
- **Αξιολόγηση βιβλιοθηκών** — PQ Code Package για ML-DSA/SLH-DSA. Υποψήφια τα `mldsa-native` και `slhdsa-c`. Η ενσωμάτωση και τα ακριβή revisions εκκρεμούν.
- **Προτεινόμενη διάταξη** — Κοινό interface benchmark για keypair, detached sign και verify. Ξεχωριστά entry points για host και STM32 και κοινή μορφή CSV για σύγκριση.
- **Ιχνηλάτηση Falcon** — Από `api.h` στο `pqclean.c`, έπειτα στα `keygen.c`, `sign.c`, `vrfy.c`. Κατέγραψε το upstream revision πριν τεκμηριώσεις την ακριβή ακολουθία κλήσεων.


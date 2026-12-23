"""NUCLEO-H753ZI: Release, linker memory, ST-LINK flash and UART capture."""

# Πώς διαβάζω το script
# Ξεκίνα από τη main() προς το τέλος του αρχείου. Εκεί φαίνονται με τη σειρά
# τα βήματα που κάναμε με το χέρι στο VS Code. Οι συναρτήσεις πιο πάνω
# εξηγούν πώς γίνεται το κάθε βήμα.
#
# Παραδείγματα από το terminal του VS Code μέσα στο code/firmware/nucleo-h753zi
#   python ../../scripts/run_release.py --list
#   python ../../scripts/run_release.py --library pqcp --all --opt O2 --build-only
#   python ../../scripts/run_release.py --library pornin --all --opt O2 --build-only
# Χωρίς --library επιλέγεται η PQClean. Το --all αφορά την επιλεγμένη βιβλιοθήκη.
#   python ../../scripts/run_release.py ml-dsa-44 --build-only
#   python ../../scripts/run_release.py ml-dsa-44 --port COM12
#   python ../../scripts/run_release.py --all --opt O2 --port COM12
#   python ../../scripts/run_release.py --all --port COM12 --resume 20261219_170449_557047
#
# Το --opt O2 περνάει το -O2 στον compiler. Χωρίς --opt διατηρούμε το -O0.
# Για --resume δίνουμε την ίδια βελτιστοποίηση με την αρχική εκτέλεση.
# Η τελευταία εντολή συνεχίζει την παλιά εκτέλεση με -O0.
# Χωρίς --resume οι μετρήσεις ξεκινούν από την αρχή.
#
# Το --list εμφανίζει τις επιλογές. Το --build-only σταματά μετά το memory.csv.
# Με --port το script γράφει το νέο firmware στην πλακέτα. Κλείσε πρώτα
# τη σύνδεση του Serial Monitor, γιατί η Python χρειάζεται την ίδια θύρα.
# Μπορείς να δώσεις περισσότερα ονόματα στη σειρά ή --all για όλα τα σχήματα.

import argparse
import csv
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import time
from datetime import datetime

# Το αρχείο βρίσκεται στο PQC-Sign-MCU/code/scripts/. Με το parents[2] ανεβαίνουμε
# τρία επίπεδα από το αρχείο και βρίσκουμε τη ρίζα του project.
# Έτσι η Python βρίσκει το firmware από όποιον φάκελο κι αν την καλέσουμε.
PROJECT_ROOT = Path(__file__).resolve().parents[2]
FW = PROJECT_ROOT / "code" / "firmware" / "nucleo-h753zi"
RESULTS = PROJECT_ROOT / "results" / FW.name

# Η σειρά των περιοχών εδώ ορίζει τη σειρά των στηλών στο memory.csv.
REGIONS = ("FLASH", "DTCMRAM", "STACKRAM", "RAM", "RAM_D2", "RAM_D3", "ITCMRAM")

# Η κεφαλίδα και η σειρά των πράξεων πρέπει να συμφωνούν με το firmware
# (pqc_timer.c και pqc_test.c). Το CLOCK είναι η αναμενόμενη συχνότητα σε Hz.
HEADER = ("Algorithm,Operation,Iteration,DWT_Raw_Cycles,TIM2_us,Wraps,"
          "Total_Cycles,Time_ms,Core_Hz,Status")
OPERATIONS = ("Keygen", "Sign", "Verify")
CLOCK = 64_000_000
MEMORY_HEADER = ["Algorithm", "Preset", "Optimization", *[r + "_B" for r in REGIONS], "ELF_SHA256"]
TIMING_HEADER = HEADER.split(",") + ["Signature_Bytes"]


# Η μπάρα μετρά τις ολοκληρωμένες παραλλαγές. Οι χρόνοι των αλγορίθμων
# διαφέρουν πολύ, οπότε το ποσοστό δεν προβλέπει πόση ώρα απομένει.
class Progress:
    def __init__(self, total, build_only, opt_flag):
        self.total = total
        self.done = 0
        self.stage = ""
        self.build_only = build_only
        self.live = sys.stdout.isatty()
        self.start = time.monotonic()
        print(f"\nNUCLEO-H753ZI  |  Release {opt_flag}  |  Ctrl+C για διακοπή")
        if build_only:
            print("Μόνο build  |  Μνήμη σε bytes")
        else:
            print("Μετρήσεις σε ms  |  Το ρολόι δείχνει τη διάρκεια της παραλλαγής.")
            print(f"{'Έτοιμα':<12} {'Παραλλαγή':<26} {'Keygen':>11} {'Sign':>11} {'Verify':>10}")
        print("-" * min(shutil.get_terminal_size().columns - 1, 76))

    def begin(self, name):
        self.name = name
        self.start = time.monotonic()
        self.show("Προετοιμασία")

    def show(self, stage=None):
        # Με \r ο δρομέας επιστρέφει στην αρχή της ίδιας γραμμής. Ανανεώνουμε
        # μόνο την ένδειξη προόδου. Οι ολοκληρωμένες γραμμές μένουν από πάνω.
        if stage is None and not self.live:
            return
        if stage is not None:
            self.stage = stage
        elapsed = int(time.monotonic() - self.start)
        clock = f"{elapsed // 3600:02}:{elapsed // 60 % 60:02}:{elapsed % 60:02}"
        pct = f"{100 * self.done / self.total:.1f}".replace(".", ",")
        count = f"{self.done}/{self.total}  {pct}%"
        details = f"{self.name}  |  {self.stage}  |  {clock}"
        width = min(110, shutil.get_terminal_size().columns - 1)
        # Σε στενό terminal δίνουμε προτεραιότητα στο ποσοστό και στο στάδιο.
        length = min(24, width - len(count) - len(details) - 6)
        filled = length * self.done // self.total
        bar = "[" + "#" * filled + "-" * (length - filled) + "]  " if length >= 6 else ""
        line = f"{count}  {bar}{details}"
        if self.live:
            print("\r" + line[:width].ljust(width), end="", flush=True)
        else:
            print(line, flush=True)

    def complete(self, name, values, previous=False):
        # Αυξάνουμε τον μετρητή αφού έχουν αποθηκευτεί οι εγγραφές στο CSV.
        self.done += 1
        if self.live:
            print("\r" + " " * min(110, shutil.get_terminal_size().columns - 1), end="\r")
        if self.build_only:
            result = f"FLASH {values[0]} B   DTCMRAM {values[1]} B"
        else:
            # Η όγδοη στήλη κάθε γραμμής είναι ο χρόνος σε ms.
            times = [row[7].replace(".", ",") for row in values]
            result = f"{times[0]:>11} {times[1]:>11} {times[2]:>10}"
        status = "ήδη OK" if previous else "OK"
        print(f"{self.done:>2}/{self.total:<2}  {status:<5} {name:<26} {result}", flush=True)
        if self.done == self.total:
            print(f"\n{self.done}/{self.total}  [####################]  100%  Ολοκληρώθηκαν όλα.")


# Επιλογή αλγορίθμου από τα έτοιμα CMake presets
def presets(library="pqclean"):
    # Φτιάχνουμε ένα λεξικό που αντιστοιχίζει το όνομα που πληκτρολογούμε
    # στο όνομα του preset. Π.χ. result["ml-dsa-44"] = "ml-dsa-44-release".
    data = json.loads((FW / "CMakePresets.json").read_text(encoding="utf-8-sig"))
    result = {}
    for preset in data["configurePresets"]:
        cache = preset.get("cacheVariables", {})
        # Δύο βιβλιοθήκες διαθέτουν ML-DSA με το ίδιο όνομα παραλλαγής.
        if cache.get("PQC_LIBRARY", "pqclean") != library:
            continue
        # Παραλείπουμε τα Debug και το γενικό Release που δεν ορίζει αλγόριθμο.
        if cache.get("CMAKE_BUILD_TYPE") == "Release" and "PQC_ALGORITHM" in cache:
            result[cache["PQC_ALGORITHM"]] = preset["name"]
    return result


# Εντοπισμός των εργαλείων του STM32Cube στα Windows
def setup_tools():
    # Το CMake ρυθμίζει το project, το Ninja οργανώνει το build και ο
    # arm-none-eabi-gcc μεταγλωττίζει για τον Cortex-M7.
    # Πρώτα ψάχνουμε στο CUBE_BUNDLE_PATH και μετά στην προεπιλεγμένη διαδρομή
    # αν δεν έχει οριστεί η μεταβλητή.
    root = Path(os.environ.get("CUBE_BUNDLE_PATH", Path.home() / "AppData/Local/stm32cube/bundles"))
    for package, exe in (("cmake", "cmake"), ("ninja", "ninja"),
                         ("gnu-tools-for-stm32", "arm-none-eabi-gcc")):
        # Συγκρίνουμε αριθμούς έκδοσης ώστε η 4.10 να θεωρείται νεότερη από την 4.9.
        def version(path):
            return tuple(map(int, re.findall(r"\d+", path.parents[1].name)))
        candidates = list((root / package).glob("*/bin/" + exe + ".exe"))
        if candidates:
            folder = max(candidates, key=version).parent
            # Η αλλαγή στο PATH ισχύει μόνο για το script και τα προγράμματα που ξεκινά.
            os.environ["PATH"] = str(folder) + os.pathsep + os.environ["PATH"]
        if not shutil.which(exe):
            raise RuntimeError(f"Missing tool: {exe}. Check CUBE_BUNDLE_PATH.")
    return shutil.which("cmake")


# Προετοιμασία της εντολής Flash που αντιστοιχεί στο Ctrl+Alt+F
def flash_command(elf):
    # Διαβάζουμε από το tasks.json το ίδιο πρόγραμμα και τα ίδια ορίσματα
    # που χρησιμοποιεί η εργασία Flash STM32. Εδώ ετοιμάζουμε μόνο την εντολή.
    config = json.loads((FW / ".vscode/tasks.json").read_text(encoding="utf-8-sig"))
    task = next((t for t in config["tasks"] if t["label"] == "Flash STM32"), None)
    if not task or task["type"] != "process":
        raise RuntimeError("Missing Flash STM32 process task in .vscode/tasks.json")

    # Το VS Code συμπληρώνει αυτόματα τη διαδρομή του ενεργού εκτελέσιμου.
    # Η Python θα βάλει στη θέση της το .elf που ανήκει στο δικό μας build.
    target = r"${command:cmake.getLaunchTargetPath}"
    args = task["args"]
    # -c port=SWD συνδέεται μέσω ST-LINK, -d γράφει το αρχείο στην πλακέτα,
    # -v επαληθεύει την εγγραφή και -rst κάνει reset για να ξεκινήσει το firmware.
    # Αν αλλάξει η σειρά ή το περιεχόμενο των ορισμάτων, σταματάμε για έλεγχο.
    if args != ["-c", "port=SWD", "-d", target, "-v", "-rst"]:
        raise RuntimeError("Flash STM32 task changed. Check SWD, download, verify and reset.")
    program = Path(task["command"])
    if program.name.lower() != "stm32_programmer_cli.exe" or not program.is_file():
        raise RuntimeError(f"Check STM32CubeProgrammer path in tasks.json: {program}")
    # Επιστρέφουμε λίστα με το πρόγραμμα και τα ορίσματα. Η run() θα την εκτελέσει.
    return [str(program), *(str(elf) if a == target else a for a in args)]


# Κοινή συνάρτηση εκτέλεσης εξωτερικών εντολών
def run(cmd, log, timeout=300):
    # Εκτελούμε την εντολή μέσα στο firmware (cwd=FW). Κρατάμε την κανονική
    # έξοδο και τα σφάλματα στο ίδιο αρχείο log. Το timeout μετριέται σε δευτερόλεπτα.
    with log.open("wb") as stream:
        result = subprocess.run(cmd, cwd=FW, stdout=stream, stderr=subprocess.STDOUT,
                                timeout=timeout)
    text = log.read_text(encoding="utf-8", errors="replace")

    # Αν η εντολή αποτύχει, εμφανίζουμε το τέλος του log και σταματάμε.
    # Έτσι ένα αποτυχημένο build δεν οδηγεί σε Flash ενός παλιού .elf.
    if result.returncode:
        raise RuntimeError(f"{log.name} failed ({result.returncode})\n{text[-2000:]}")
    return text


# Έλεγχος του Configure πριν ξεκινήσει η μεταγλώττιση
def check_build(directory, algorithm, opt_flag, library="pqclean"):
    # Στο CMakeCache.txt ελέγχουμε ποια παραλλαγή και ποιο build type επέλεξε το CMake.
    cache = (directory / "CMakeCache.txt").read_text(encoding="utf-8")
    for key, value in (("CMAKE_BUILD_TYPE", "Release"), ("PQC_ALGORITHM", algorithm),
                       ("PQC_LIBRARY", library)):
        if not re.search(rf"^{key}:\w+={re.escape(value)}$", cache, re.M):
            raise RuntimeError(f"Unexpected {key}")

    # Το όνομα Release από μόνο του δεν λέει ποια βελτιστοποίηση θα γίνει.
    # Διαβάζουμε τις εντολές που ετοίμασε το CMake για κάθε πηγαίο αρχείο.
    commands = json.loads((directory / "compile_commands.json").read_text(encoding="utf-8"))
    # Ελέγχουμε και την επιλογή του προσαρμογέα στο ίδιο το αρχείο του τεστ.
    if library == "pqclean":
        expected = "-DTEST_PREFIX=PQCLEAN_" + algorithm.upper().replace("-", "") + "_CLEAN_"
    elif library == "pqcp":
        expected = "-DTEST_MLDSA_NATIVE" if algorithm.startswith("ml-dsa-") else "-DTEST_SLHDSA"
    else:
        expected = "-DTEST_FNDSA"
    found = False
    for entry in commands:
        flags = entry["command"].split()
        # Θέλουμε μόνο το επιλεγμένο επίπεδο και -g0 (χωρίς πληροφορίες
        # αποσφαλμάτωσης). Απορρίπτουμε επίσης το DEBUG και τη βελτιστοποίηση
        # κατά τη σύνδεση των αρχείων (-flto).
        levels = [f for f in flags if f.startswith("-O")]
        if levels != [opt_flag] or "-g0" not in flags or "-DDEBUG" in flags or any(
                flag.startswith("-flto") for flag in flags):
            raise RuntimeError(f"Unexpected Release flags in {entry['file']}: {levels}")
        if Path(entry["file"]).name == "pqc_test.c":
            found = expected in flags
    if not found:
        raise RuntimeError(f"Missing {expected} in pqc_test.c")


# Ανάγνωση της αναφοράς μνήμης που τυπώνει ο linker στο τέλος του build
def memory_report(text):
    # Κρατάμε τη στήλη Used Size σε bytes. Για παράδειγμα, στη γραμμή
    # "FLASH: 63812 B  2 MB  3.04%" κρατάμε το 63812. Τα 2 MB είναι η χωρητικότητα.
    units = {"B": 1, "KB": 1024, "MB": 1024 ** 2}
    sizes = {name: int(n) * units[u] for name, n, u in re.findall(
        r"^\s*(\w+):\s+(\d+)\s+(B|KB|MB)\s+\d+\s+(?:B|KB|MB)\s+", text, re.M)}
    # Τα 256 KB της STACKRAM είναι η δέσμευση του linker. Η μέγιστη χρήση
    # του stack κατά την εκτέλεση χρειάζεται ξεχωριστή μέτρηση στην πλακέτα.
    if not all(name in sizes for name in REGIONS) or sizes["STACKRAM"] != 256 * 1024:
        raise RuntimeError("Incomplete memory report or unexpected stack reservation")
    return [sizes[key] for key in REGIONS]


# Προσθήκη γραμμών σε CSV χωρίς να χαθούν οι προηγούμενες παραλλαγές
def append_csv(path, header, rows):
    # Η λειτουργία "a" προσθέτει στο τέλος. Γράφουμε την κεφαλίδα μόνο την πρώτη φορά.
    new = not path.exists()
    with path.open("a", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream)
        if new:
            writer.writerow(header)
        writer.writerows(rows)


# Κρατάμε ανέπαφες τις παλιές ονομασίες για την PQClean και το --resume.
def serial_name(library, algorithm):
    return algorithm if library == "pqclean" else f"{library}/{algorithm}"


# Έλεγχος μίας χρονομέτρησης που έστειλε η πλακέτα
def validate_row(line, algorithm, operation):
    # Το firmware έχει ήδη μετρήσει τον χρόνο. Η Python αφαιρεί το πρόθεμα
    # CSV, χωρίζει τις στήλες και ελέγχει αν συμφωνούν μεταξύ τους.
    fields = line.removeprefix("CSV,").split(",")
    if len(fields) != 10 or fields[-1] != "OK":
        raise ValueError(f"Invalid timing: {line}")
    label, op, iteration, raw, timer, wraps, total, ms, hz, _ = fields
    # Στη σειριακή εμφανίζεται π.χ. SPHINCS+-sha2-128f-simple, ενώ στο preset
    # λέγεται sphincs-sha2-128f-simple. Ελέγχουμε επίσης τη σειρά των πράξεων,
    # τη μοναδική επανάληψη του τρέχοντος firmware και τη συχνότητα.
    if (label.lower().replace("sphincs+", "sphincs") != algorithm
            or op != operation or iteration != "1" or int(hz) != CLOCK):
        raise ValueError(f"Unexpected firmware, operation or clock: {line}")
    raw, timer, wraps, total = map(int, (raw, timer, wraps, total))

    # Στα 64 MHz έχουμε 64 κύκλους ανά μs. Με // κρατάμε το ακέραιο μέρος
    # όπως κάνει το firmware. Αν αλλάξει το ρολόι, χρειάζονται αλλαγή και
    # οι συντελεστές 64 και 640 παρακάτω, μαζί με το CLOCK.
    us = total // 64
    # Ο DWT είναι 32 bit. Το raw είναι η διαφορά modulo 2^32 και το wraps
    # είναι οι πλήρεις περίοδοι που προσθέτουμε για να πάρουμε το total.
    # Ο TIM2 μετρά μs και το firmware καλύπτει μία υπερχείλισή του (όριο 2^33).
    # Δεχόμαστε απόκλιση έως 10 μs, δηλαδή 640 κύκλους. Τέλος ελέγχουμε
    # το Time_ms. Για παράδειγμα, 124329 μs γράφονται ως 124.329 ms.
    if (not 0 <= raw < 2**32 or not 0 < timer < 2**33 or wraps < 0
            or total != raw + wraps * 2**32 or abs(total - timer * 64) > 640
            or ms != f"{us // 1000}.{us % 1000:03d}"):
        raise ValueError(f"Inconsistent DWT/TIM2 timing: {line}")
    return fields


# Με --resume διαβάζουμε μια προηγούμενη εκτέλεση. Δεν γράφουμε στον παλιό
# φάκελο. Αν μια παραλλαγή είχε μόνο build ή μισή μέτρηση, θα τρέξει ξανά.
def resume_results(previous, output, choices, progress, opt_flag, library="pqclean"):
    def read_csv(name, header):
        path = previous / name
        if not path.is_file():
            return []
        with path.open(encoding="utf-8-sig", newline="") as stream:
            reader = csv.reader(stream)
            if next(reader, None) != header:
                raise ValueError(f"Unexpected CSV columns: {path}")
            return list(reader)

    memory = read_csv("memory.csv", MEMORY_HEADER)
    timings = read_csv("timings.csv", TIMING_HEADER)
    if not timings:
        raise ValueError(f"No completed board measurements in {previous}")
    completed = set()
    for name, preset in choices.items():
        label = serial_name(library, name)
        rows = [r for r in timings if r and r[0].lower().replace("sphincs+", "sphincs") == label]
        if len(rows) < 3:
            continue
        # Κρατάμε μόνο πλήρη τριάδα με σωστή παραλλαγή, έκδοση και ρολόι.
        mem = [r for r in memory if r and r[0] == name]
        if (len(rows) != 3 or len(mem) != 1 or len(mem[0]) != len(MEMORY_HEADER)
                or mem[0][1:3] != [preset, opt_flag]):
            raise ValueError(f"Ambiguous or incompatible data for {name}")
        serial_log = previous / name / "serial.log"
        if not serial_log.is_file():
            continue
        lines = serial_log.read_text(encoding="utf-8").splitlines()
        if "Modified signature rejected: OK" not in lines:
            continue
        for row, operation in zip(rows, OPERATIONS):
            line = "CSV," + ",".join(row[:-1])
            validate_row(line, label, operation)
            if line not in lines or f"Signing OK: {int(row[-1])} bytes" not in lines:
                raise ValueError(f"Serial log disagrees with CSV for {name}")
        # Αντιγράφουμε μόνο τα log και τις έγκυρες εγγραφές της παραλλαγής.
        (output / name).mkdir()
        for log in (previous / name).glob("*.log"):
            shutil.copy2(log, output / name / log.name)
        append_csv(output / "memory.csv", MEMORY_HEADER, mem)
        append_csv(output / "timings.csv", TIMING_HEADER, rows)
        completed.add(name)
        progress.complete(name, rows, previous=True)
    (output / "resumed_from.txt").write_text(previous.name + "\n", encoding="utf-8")
    return completed


# Ανάγνωση της σειριακής μέχρι να ολοκληρωθεί η δοκιμή
def receive(port, algorithm, log, progress):
    # Κρατάμε προσωρινά τις τρεις γραμμές στη λίστα rows. Το signature
    # θα περιέχει το πραγματικό μήκος της υπογραφής σε bytes.
    rows = []
    signature = None
    clock_ok = header_ok = False
    started = False
    # Περιμένουμε αρχικά έως 30 s. Το monotonic() χρησιμοποιείται μόνο για
    # τα όρια αναμονής στον υπολογιστή. Οι χρόνοι των πράξεων έρχονται από το MCU.
    progress.show("Εκκίνηση")
    deadline = time.monotonic() + 30
    with log.open("w", encoding="utf-8", buffering=1) as stream:
        while time.monotonic() < deadline:
            data = port.readline()
            # Μια άδεια ανάγνωση είναι φυσιολογική όσο η πλακέτα υπολογίζει.
            if not data:
                # Το readline περιμένει έως ένα δευτερόλεπτο. Ανανεώνουμε το
                # ρολόι ακόμη και αν η υπογραφή διαρκεί πάνω από μία ώρα.
                progress.show()
                continue
            line = data.decode("ascii", errors="replace").strip()
            # Κρατάμε ολόκληρη τη σειριακή στο log. Στο terminal φαίνεται το στάδιο.
            print(line, file=stream)

            # Το Timer check σηματοδοτεί την εκκίνηση. Αν εμφανιστεί ξανά,
            # έγινε νέο ξεκίνημα και δεν μπορούμε να συνδυάσουμε τις μετρήσεις.
            if line.startswith("Timer check:"):
                if started:
                    raise RuntimeError("Board restarted during measurement")
                started = True
            if "FAILED" in line or "INVALID" in line:
                raise RuntimeError(line)
            if not started:
                continue
            if line == f"Core clock: {CLOCK} Hz":
                clock_ok = True
            elif line == "CSV," + HEADER:
                header_ok = True
                progress.show("Keygen")
                # Η SHAKE-192s χρειάστηκε πάνω από 90 λεπτά σε Debug. Δίνουμε έως
                # 8500 s ανά πράξη, λίγο κάτω από το όριο του TIM2 με μία υπερχείλιση.
                deadline = time.monotonic() + 8500
            elif line.startswith("Signing OK:"):
                # Από το "Signing OK: 2420 bytes" παίρνουμε τον τρίτο όρο, δηλαδή 2420.
                signature = int(line.split()[2])
            elif line.startswith("CSV,"):
                if not (header_ok and clock_ok) or len(rows) >= 3:
                    raise ValueError("Unexpected CSV header or row count")
                # Όταν έχουμε 0, 1 ή 2 εγγραφές, περιμένουμε αντίστοιχα
                # Keygen, Sign ή Verify. Μετά το Verify δίνουμε 300 s για τον αρνητικό έλεγχο.
                rows.append(validate_row(line, algorithm, OPERATIONS[len(rows)]))
                progress.show(OPERATIONS[len(rows)] if len(rows) < 3 else "Έλεγχος αλλοίωσης")
                deadline = time.monotonic() + (300 if len(rows) == 3 else 8500)
            elif line == "Modified signature rejected: OK":
                # Η αλλοιωμένη υπογραφή πρέπει να απορριφθεί. Μόνο τότε επιστρέφουμε
                # τις τρεις γραμμές στη main() ώστε να γραφτούν μαζί στο timings.csv.
                if len(rows) != 3 or not signature or signature < 0:
                    raise ValueError("Incomplete test")
                return [row + [signature] for row in rows]
    raise TimeoutError(f"UART timeout. Check {log}")


# Έλεγχος ότι ο προγραμματιστής και η σειριακή ανήκουν στην ίδια πλακέτα
def check_probe(program, port_name, folder):
    from serial.tools import list_ports
    # Το pyserial μάς δίνει τον σειριακό αριθμό USB της επιλεγμένης COM.
    port = next((p for p in list_ports.comports() if p.device.upper() == port_name.upper()), None)
    if not port or not port.serial_number:
        raise RuntimeError(f"Cannot identify ST-LINK on {port_name}")

    # Το -l stlink ζητά από τον προγραμματιστή τη λίστα των ST-LINK.
    # Προχωράμε μόνο με μία NUCLEO-H753ZI και τον ίδιο σειριακό αριθμό.
    listing = run([program, "-l", "stlink"], folder / "probe.log", 30)
    probes = re.findall(r"ST-LINK SN\s*:\s*(\w+)", listing)
    if probes != [port.serial_number] or "NUCLEO-H753ZI" not in listing:
        raise RuntimeError("Connect only the NUCLEO-H753ZI and check --port")


# ================ ΚΥΡΙΑ ΡΟΗ ΤΟΥ SCRIPT ================
def main():
    # 1. Διαβάζουμε τις επιλογές που έγραψε ο χρήστης στο terminal.
    # Το argparse μετατρέπει π.χ. το --port COM12 σε args.port = "COM12".
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("algorithms", nargs="*", help="e.g. ml-dsa-44 ml-dsa-65")
    parser.add_argument("--library", choices=("pqclean", "pqcp", "pornin"), default="pqclean",
                        help="PQClean, PQ Code Package or c-fn-dsa-alt (default: pqclean)")
    parser.add_argument("--all", action="store_true", help="all variants of the selected library")
    parser.add_argument("--list", action="store_true", help="show available variants")
    parser.add_argument("--opt", choices=("O0", "O1", "O2", "O3", "Os"), default="O0",
                        help="Release optimisation level (default: O0)")
    # Οι επιλογές --build-only και --port αποκλείουν η μία την άλλη.
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--build-only", action="store_true", help="no serial or flash")
    mode.add_argument("--port", help="flash and capture on this port, e.g. COM12")
    parser.add_argument("--resume", metavar="RUN_ID",
                        help="copy completed results from an earlier --all run and finish the rest")
    args = parser.parse_args()
    # Π.χ. το O2 χρησιμοποιείται στους φακέλους και το -O2 στον έλεγχο και στο CSV.
    opt_flag = "-" + args.opt
    choices = presets(args.library)
    if args.list:
        print("\n".join(choices))
        return

    # Διαλέγουμε είτε συγκεκριμένα ονόματα είτε --all. Η ισότητα εδώ
    # σημαίνει ότι δόθηκαν και τα δύο ή ότι δεν δόθηκε κανένα.
    if args.all == bool(args.algorithms):
        parser.error("Choose one or more algorithms OR --all")
    selected = list(choices) if args.all else args.algorithms
    if len(set(selected)) != len(selected) or set(selected) - choices.keys():
        parser.error("Unknown or duplicate algorithm. See --list")
    if not (args.build_only or args.port):
        parser.error("Specify --build-only or --port COM12")

    # Δεχόμαστε μόνο το όνομα ενός φακέλου με ημερομηνία στο ίδιο επίπεδο βελτιστοποίησης.
    if args.resume is not None and not (
            args.all and args.port and re.fullmatch(r"[0-9]{8}_[0-9]{6}_[0-9]{6}", args.resume)):
        parser.error("--resume requires --all --port COMxx and a run ID like 20261219_170449_557047")

    # 2. Ετοιμάζουμε τα εργαλεία. Το pyserial χρειάζεται μόνο για την πλακέτα.
    cmake = setup_tools()
    if args.port:
        try:
            import serial
        except ImportError:
            raise RuntimeError("Install pyserial with python -m pip install pyserial==3.5")

    # 3. Δημιουργούμε νέο φάκελο με ημερομηνία και ώρα για αυτή την εκτέλεση.
    # Όλες οι επιλεγμένες παραλλαγές μοιράζονται τα δύο CSV του φακέλου.
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    # Οι παλιές μετρήσεις της PQClean παραμένουν προσβάσιμες με --resume.
    base = RESULTS if args.library == "pqclean" else RESULTS / args.library
    output = base / f"Release-{args.opt}" / stamp
    print("Βιβλιοθήκη:", args.library)
    output.mkdir(parents=True)
    print("Αποτελέσματα:", output, flush=True)
    progress = Progress(len(selected), args.build_only, opt_flag)
    completed = set()
    if args.resume:
        completed = resume_results(output.parent / args.resume, output, choices, progress, opt_flag, args.library)

    # 4. Επαναλαμβάνουμε τα παρακάτω βήματα μία φορά για κάθε παραλλαγή.
    for algorithm in selected:
        if algorithm in completed:
            continue
        progress.begin(algorithm)
        # Το directory περιέχει τα αρχεία του build και το εκτελέσιμο .elf.
        # Το folder κρατά τα log της συγκεκριμένης παραλλαγής για αυτή τη δοκιμή.
        directory = FW / "build" / f"{choices[algorithm]}-{args.opt}"
        folder = output / algorithm
        folder.mkdir()
        elf = directory / "nucleo-h753zi.elf"

        # Αν ζητήθηκε Flash, ετοιμάζουμε την εντολή και ελέγχουμε τη σύνδεση.
        if args.port:
            progress.show("ST-LINK")
            flash = flash_command(elf)
            check_probe(flash[0], args.port, folder)

        # 5. Configure. Το --preset επιλέγει αλγόριθμο και Release.
        # Το -B δίνει ξεχωριστό φάκελο ώστε να μη χρησιμοποιήσουμε παλιό build.
        # Το -D μεταφέρει την επιλογή στο CMakeLists.txt για C και Assembly.
        # Πριν το build ελέγχουμε τις πραγματικές εντολές για κάθε αρχείο.
        progress.show("Configure")
        run([cmake, "--preset", choices[algorithm], "-B", str(directory),
             f"-DPQC_LIBRARY:STRING={args.library}", f"-DPQC_RELEASE_OPT:STRING={args.opt}"], folder / "configure.log")
        check_build(directory, algorithm, opt_flag, args.library)

        # 6. Build. Το --clean-first καθαρίζει τα προηγούμενα προϊόντα του
        # συγκεκριμένου build ώστε να ξανατρέξει ο linker και να τυπώσει μνήμη.
        # Το --parallel 4 επιτρέπει έως τέσσερις εργασίες ταυτόχρονα στον υπολογιστή.
        progress.show("Build")
        log = run([cmake, "--build", str(directory), "--clean-first", "--parallel", "4"],
                  folder / "build.log")

        # 7. Αποθηκεύουμε μία γραμμή μνήμης ανά παραλλαγή. Το SHA-256 του .elf
        # μας επιτρέπει να αναγνωρίσουμε ποιο ακριβώς εκτελέσιμο δημιουργήθηκε.
        sizes = memory_report(log)
        digest = hashlib.sha256(elf.read_bytes()).hexdigest()
        append_csv(output / "memory.csv", MEMORY_HEADER,
                   [[algorithm, choices[algorithm], opt_flag, *sizes, digest]])

        # Με --build-only περνάμε εδώ στην επόμενη παραλλαγή, χωρίς άνοιγμα COM ή Flash.
        if args.build_only:
            progress.complete(algorithm, sizes)
            continue

        # 8. Ανοίγουμε πρώτα τη σειριακή στα 115200 baud ώστε να μη χάσουμε
        # τα πρώτα μηνύματα που θα στείλει η πλακέτα αμέσως μετά το reset.
        # Το timeout=1 αφορά κάθε ανάγνωση της θύρας, όχι τη διάρκεια της υπογραφής.
        progress.show(args.port)
        with serial.Serial(args.port, 115200, timeout=1) as uart:
            # Αδειάζουμε τυχόν παλιά δεδομένα από τη θύρα πριν γράψουμε το νέο firmware.
            uart.reset_input_buffer()
            # ΕΔΩ γίνεται το Flash. Η εντολή του tasks.json γράφει, ελέγχει και κάνει reset.
            progress.show("Flash")
            run(flash, folder / "flash.log", 120)
            # Η πλακέτα εκτελεί την pqc_test() και η Python διαβάζει τα αποτελέσματα.
            rows = receive(uart, serial_name(args.library, algorithm), folder / "serial.log", progress)

        # 9. Η θύρα έχει κλείσει. Προσθέτουμε τις έγκυρες μετρήσεις στο timings.csv.
        append_csv(output / "timings.csv", TIMING_HEADER, rows)
        progress.complete(algorithm, rows)
    print("Αποτελέσματα:", output)


# Από εδώ ξεκινά η Python όταν καλούμε το αρχείο από το terminal.
# Με Ctrl+C ή σφάλμα σταματά η σειρά δοκιμών. Τα ήδη γραμμένα αρχεία μένουν.
if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit("\nΔιακοπή. Τα αποτελέσματα που γράφτηκαν και τα log διατηρήθηκαν.")
    except (OSError, RuntimeError, ValueError, subprocess.SubprocessError) as error:
        sys.exit(f"\nΣφάλμα: {error}")

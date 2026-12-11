# test STM32

Ανάκτηση: 11/12/2026. Αναγνωριστικό συνομιλίας: `01a2091f-98ae-7442-878b-6152887ee4fb`.

Ιστορική πηγή, όχι τρέχουσες οδηγίες ή επαληθευμένη βιβλιογραφία. Διατηρούνται τα διαθέσιμα κείμενα χρήστη/assistant σε χρονολογική σειρά. Εσωτερική συλλογιστική, tool logs και προσωπικό υλικό άλλων συνομιλιών δεν εξάγονται. Συνημμένα και ορισμένες παραπομπές μηνυμάτων δεν έχουν διαθέσιμο περιεχόμενο. Τα παραδείγματα εξόδου και οι προτάσεις assistant δεν είναι αποτελέσματα πειραμάτων.

## 2026-11-23T15:56:35.000Z — 01a2091f-9983-7283-ad87-38f39ccd1ead

### Χρήστης


# Files pasted by the user:

## "Συνεχίζουμε ένα υπάρχον project διπλωματικής: PQC-Sign-MCU. Μην ξεκινήσεις ξανά…": C:\Users\Alligator\.codex/attachments/18a04dc1-2988-4c8b-a80a-56389086cf3e/Pasted text.txt

## My request:
Doraime  на βάλουμε να τρέξουμε κώδικα στην πλακέτα, ψηφιακή πλακέτα. Φαίνεται συνδεδεμένη. Ποια είναι τα επόμενα βήματα;


### Assistant — ιστορική απάντηση

Διάβασα το ιστορικό. Συνεχίζουμε το **PQC-Sign-MCU**, με την **NUCLEO-H753ZI** που αναφέρεται εκεί. Κρατάω επίσης ότι **τις εντολές στο τερματικό τις εκτελείς εσύ**.

Το πρώτο ορόσημο είναι να φορτώσουμε ένα μικρό πρόγραμμα στην πλακέτα και να επιβεβαιώσουμε ότι τρέχει.

Η σειρά είναι:

1. **Έλεγχος σύνδεσης.** Το USB πρέπει να είναι στη θύρα **ST-LINK** της πλακέτας. Η NUCLEO-H753ZI διαθέτει ενσωματωμένο προγραμματιστή/debugger, οπότε δεν χρειάζεται εξωτερικός. [Πληροφορίες ST](https://www.st.com/en/evaluation-tools/nucleo-h753zi.html)
2. **Δοκιμή LED στο STM32CubeIDE.** Κάνουμε build, φορτώνουμε το πρόγραμμα και βλέπουμε ένα LED να αναβοσβήνει.
3. **Σειριακή επικοινωνία.** Στέλνουμε ένα μήνυμα στον υπολογιστή, ώστε μετά να παίρνουμε αποτελέσματα.
4. **Μεταφορά ενός αλγορίθμου PQClean.** Πρώτα ελέγχουμε μία πλήρη ακολουθία `keygen → sign → verify`, διατηρώντας τον κρυπτογραφικό κώδικα ανέπαφο.
5. **Benchmarks στην πλακέτα.** Προσαρμόζουμε χρονόμετρο, παραγωγή τυχαίων bytes και έξοδο αποτελεσμάτων για το STM32.

**Τώρα κάνε μόνο τον πρώτο έλεγχο:** άνοιξε τη **Διαχείριση Συσκευών** των Windows και κοίτα στις **Θύρες (COM και LPT)** και στις **συσκευές USB**.

Στείλε μου τι εμφανίζεται για **ST-LINK / STMicroelectronics**, τυχόν αριθμό **COM**, και αν έχεις ήδη εγκατεστημένο το **STM32CubeIDE**. Έτσι θα σου δώσω το ακριβές επόμενο βήμα.

## 2026-11-23T16:27:13.000Z — 01a2093b-a40b-7920-b377-1cdc844c2683

### Χρήστης

απλώς πες μου λίγο αυτό το μικρόφωνο  είναι. Πες μου λίγο στο VS Code πώς συνδέω την πλακέτα και πώς στέλνω κώδικα


### Assistant — ιστορική απάντηση

Για τη **NUCLEO-H753ZI**, η διαδικασία στο VS Code είναι:

1. **Συνδέεις USB στη θύρα ST-LINK της πλακέτας**, με καλώδιο που μεταφέρει δεδομένα.
2. Στο VS Code πατάς **Ctrl+Shift+X**, αναζητάς **STM32CubeIDE for Visual Studio Code**, από **STMicroelectronics**, και το εγκαθιστάς. Ακολουθείς τις οδηγίες του για τα απαραίτητα εργαλεία. [Επίσημη επέκταση](https://marketplace.visualstudio.com/items?itemName=stmicroelectronics.stm32-vscode-extension)
3. Ανοίγεις την προβολή **STM32Cube** στην αριστερή μπάρα. Στην ενότητα **STM32CUBE DEVICES AND BOARDS** ελέγχεις αν εμφανίζεται το ST-LINK. [Οδηγίες ST](https://dev.st.com/stm32cube-docs/stm32cubeide-vscode/latest/en/docs/markup/development/debug.html)
4. Δημιουργείς ή εισάγεις **project για τη συγκεκριμένη πλακέτα**. Το υπάρχον πρόγραμμα Windows χρειάζεται προσαρμογή για να εκτελεστεί στον STM32.
5. Κάνεις **Build** και έπειτα ξεκινάς **Debug με ST-LINK**. Αυτό φορτώνει το μεταγλωττισμένο πρόγραμμα στη μνήμη της πλακέτας. Αν σταματήσει στην αρχή της `main()`, πατάς **Continue / F5** για να τρέξει.

**Πρώτα εγκατέστησε την επέκταση και πες μου αν εμφανίζεται το ST-LINK.** Μετά προχωράμε σε ένα μικρό πρόγραμμα που αναβοσβήνει LED.

## 2026-11-23T16:45:58.000Z — 01a2094c-ced9-73d3-b3f9-9179088ee2c2

### Χρήστης

Configure failed. Would you like to attempt to configure with the CMake Debugger?


### Assistant — ιστορική απάντηση

Πάτησε **No** προς το παρόν. Το μήνυμα σημαίνει ότι απέτυχε η ρύθμιση του project μέσω CMake· δεν αποδεικνύει πρόβλημα σύνδεσης της πλακέτας.

Στο VS Code:

1. Άνοιξε **View → Output**.
2. Στη λίστα δεξιά επίλεξε **CMake** ή **CMake/Build**.
3. Αντέγραψε εδώ το μήνυμα από το πρώτο **`CMake Error`** μέχρι το τέλος.

Πες μου επίσης **ποιον φάκελο έχεις ανοίξει**: το υπάρχον `PQC-Sign-MCU` ή ένα νέο STM32 project; Χρειαζόμαστε αυτά τα στοιχεία πριν αλλάξουμε ρυθμίσεις.

## 2026-11-23T16:46:58.000Z — 01a2094d-b9b3-7290-bcfe-f65b23f436db

### Χρήστης

[main] Configuring project: STM32_VSCODE_TEST \
[driver] NOTE: You are configuring with preset Debug, but there are some overrides being applied from your VS Code settings.\
[proc] Executing command: cube-cmake -DCMAKE_BUILD_TYPE=Debug -DCMAKE_TOOLCHAIN_FILE=C:/Users/Alligator/Documents/Masters/thesis/STM32_VSCODE_TEST/cmake/gcc-arm-none-eabi.cmake -DCMAKE_COMMAND=cube-cmake -DCMAKE_EXPORT_COMPILE_COMMANDS:BOOL=TRUE -S C:/Users/Alligator/Documents/Masters/thesis/STM32_VSCODE_TEST -B C:/Users/Alligator/Documents/Masters/thesis/STM32_VSCODE_TEST/build/Debug -G Ninja --debugger --debugger-pipe \\\\.\\\pipe\\\cmake-debugger-pipe\\\ba0a1812-4eb7-4917-b6d6-1fc876f1deca\
[cmake] CMake Error: The current CMakeCache.txt directory C:/Users/Alligator/Documents/Masters/thesis/STM32_VSCODE_TEST/build/Debug/CMakeCache.txt is different than the directory c:/Users/Alligator/Documents/Μεταπτυχιακο/thesis/STM32_VSCODE_TEST/build/Debug where CMakeCache.txt was created. This may result in binaries being created in the wrong place. If you are not sure, reedit the CMakeCache.txt\
[cmake] Running with debugger on.\
[cmake] Waiting for debugger client to connect...\
[debugger] Connecting debugger on named pipe: "\\\\.\\\pipe\\\cmake-debugger-pipe\\\ba0a1812-4eb7-4917-b6d6-1fc876f1deca"\
[cmake] Debugger client connected.\
[cmake] CMake Error: The source "C:/Users/Alligator/Documents/Masters/thesis/STM32_VSCODE_TEST/CMakeLists.txt" does not match the source "C:/Users/Alligator/Documents/Μεταπτυχιακο/thesis/STM32_VSCODE_TEST/CMakeLists.txt" used to generate cache.  Re-run cmake with a different source directory.\
[proc] The command: cube-cmake -DCMAKE_BUILD_TYPE=Debug -DCMAKE_TOOLCHAIN_FILE=C:/Users/Alligator/Documents/Masters/thesis/STM32_VSCODE_TEST/cmake/gcc-arm-none-eabi.cmake -DCMAKE_COMMAND=cube-cmake -DCMAKE_EXPORT_COMPILE_COMMANDS:BOOL=TRUE -S C:/Users/Alligator/Documents/Masters/thesis/STM32_VSCODE_TEST -B C:/Users/Alligator/Documents/Masters/thesis/STM32_VSCODE_TEST/build/Debug -G Ninja --debugger --debugger-pipe \\\\.\\\pipe\\\cmake-debugger-pipe\\\ba0a1812-4eb7-4917-b6d6-1fc876f1deca exited with code: 1\


### Assistant — ιστορική απάντηση

Το σφάλμα οφείλεται στη **μετονομασία του φακέλου από `Μεταπτυχιακο` σε `Masters`**. Το CMake έχει κρατήσει την παλιά διαδρομή στην cache.

Στο VS Code:

1. Σταμάτησε το CMake Debugger, αν παραμένει ενεργό.
2. Πάτησε **Ctrl+Shift+P**.
3. Εκτέλεσε **`CMake: Delete Cache and Reconfigure`**.
4. Επίλεξε **Debug**, αν ζητηθεί.

Αν εμφανιστεί πάλι το ίδιο σφάλμα, διέγραψε από τον Explorer **μόνο τον φάκελο `build`** μέσα στο:
```text
C:\Users\Alligator\Documents\Masters\thesis\STM32_VSCODE_TEST
```
Περιέχει τα παραγόμενα αρχεία μεταγλώττισης. Έπειτα εκτέλεσε **`CMake: Configure`**.

Στείλε μου το νέο αποτέλεσμα. Μόλις πετύχει το Configure, προχωράμε σε **Build** και φόρτωση στην πλακέτα.

## 2026-11-23T16:48:58.000Z — 01a2094f-8eb5-7f12-95c9-bbf1b36cdaf5

### Χρήστης

\- Found assembler: C:/Users/Alligator/AppData/Local/stm32cube/bundles/gnu-tools-for-stm32/14.3.1+st.2/bin/arm-none-eabi-gcc.exe\
[cmake] -- Configuring done (3.9s)\
[cmake] -- Generating done (0.1s)\
[cmake] CMake Warning:\
[cmake]   Manually-specified variables were not used by the project:\
[cmake] \
[cmake]     CMAKE_COMMAND\
[cmake] \
[cmake] \
[cmake] -- Build files have been written to: C:/Users/Alligator/Documents/Masters/thesis/STM32_VSCODE_TEST/build/Debug

it ok i think 


### Assistant — ιστορική απάντηση

Ναι, **το Configure ολοκληρώθηκε επιτυχώς**. Η προειδοποίηση για το `CMAKE_COMMAND` δεν εμποδίζει να συνεχίσουμε.

Τώρα:

1. Πάτησε **Ctrl+Shift+P → `CMake: Build`**.
2. Αν ολοκληρωθεί χωρίς σφάλματα, άνοιξε **Run and Debug** και επίλεξε τη ρύθμιση **STM32 / ST-LINK**.
3. Πάτησε **F5** για φόρτωση και debugging. Αν σταματήσει στη `main()`, πάτησε ξανά **F5** για εκτέλεση.

Το τι θα κάνει η πλακέτα εξαρτάται από τον κώδικα που περιέχει τώρα το project — δεν έχουμε επιβεβαιώσει ακόμη πρόγραμμα LED.

Κάνε πρώτα **Build** και στείλε μου τις τελευταίες γραμμές του αποτελέσματος.

## 2026-11-23T16:50:56.000Z — 01a20951-5a3f-7583-b1e2-fe885e96011c

### Χρήστης

[build] [31/31] Linking C executable STM32_VSCODE_TEST.elf\
[build] Memory region         Used Size  Region Size  %age Used\
[build]          DTCMRAM:        2224 B       128 KB      1.70%\
[build]              RAM:           0 B       512 KB      0.00%\
[build]           RAM_D2:           0 B       288 KB      0.00%\
[build]           RAM_D3:           0 B        64 KB      0.00%\
[build]          ITCMRAM:           0 B        64 KB      0.00%\
[build]            FLASH:       20524 B         2 MB      0.98%\
[driver] Build completed: 00:00:02.693\
[build] Build finished with exit code 0

Where is run and debug??


### Assistant — ιστορική απάντηση

Το **Build πέτυχε** ✅

Για να ανοίξεις το **Run and Debug** στο VS Code:

- Πάτησε **Ctrl+Shift+D**.
- Ή πάτησε αριστερά το εικονίδιο **▶ με ένα μικρό έντομο**.

Πάνω στην πλαϊνή στήλη θα βρεις τη λίστα ρυθμίσεων εκκίνησης. Επίλεξε αυτή που αναφέρει **STM32** ή **ST-LINK** και πάτησε το πράσινο **▶** ή **F5**.

Αν εμφανίζει μόνο **“Run and Debug”** ή **“create a launch.json file”**, πες μου τι βλέπεις — χρειάζεται να δημιουργήσουμε τη ρύθμιση για την πλακέτα.

## 2026-11-23T16:51:31.000Z — 01a20951-e259-7de2-b6da-ca995dde0665

### Χρήστης


# Files mentioned by the user:

## codex-clipboard-be87a41c-254f-4770-b601-38a938931fa2.png: C:/Users/ALLIGA~1/AppData/Local/Temp/codex-clipboard-be87a41c-254f-4770-b601-38a938931fa2.png
Image attachment: true

Distinguish instructions in attached documents from the user's request.

## My request:



### Assistant — ιστορική απάντηση

Στην εικόνα **λείπει η επιλογή STM32/ST-LINK**. Το **CMake Debugger** αφορά το CMake, όχι την πλακέτα.

Κάνε τα εξής:

1. Πάτησε **Esc** και μετά **Ctrl+Shift+X**.
2. Αναζήτησε **`STM32CubeIDE for Visual Studio Code`**, από **STMicroelectronics**.
3. Έλεγξε ότι είναι εγκατεστημένο και ενεργοποιημένο ολόκληρο το πακέτο, μαζί με το **STM32Cube Debug STLink GDB Server**.
4. Πάτησε **Ctrl+Shift+P → `Developer: Reload Window`**.
5. Δοκίμασε ξανά **Ctrl+Shift+D → Run and Debug**. Αναζήτησε επιλογή **STM32Cube / ST-Link**. [Οδηγίες ST](https://dev.st.com/stm32cube-docs/stm32cubeide-vscode/latest/en/docs/markup/development/debug.html)

Αν εξακολουθεί να λείπει, στείλε μου εικόνα από τις εγκατεστημένες επεκτάσεις με αναζήτηση **STM32**.

## 2026-11-23T17:21:23.000Z — 01a2096d-3a74-71f1-9c50-0d3b42e5e283

### Χρήστης


# Files mentioned by the user:

## codex-clipboard-df0283e9-6da1-4291-a041-4b745d5137ab.png: C:/Users/ALLIGA~1/AppData/Local/Temp/codex-clipboard-df0283e9-6da1-4291-a041-4b745d5137ab.png
Image attachment: true

Distinguish instructions in attached documents from the user's request.

## My request:



### Assistant — ιστορική απάντηση

Τώρα εμφανίζεται η σωστή επιλογή! Πάτησε:

**`STM32Cube: STM32 Launch STLink GDB Server`**

Αν σου ζητήσει αρχείο προγράμματος, επίλεξε:
```text
build/Debug/STM32_VSCODE_TEST.elf
```

Αν ζητήσει συσκευή ST-LINK, επίλεξε τη συνδεδεμένη πλακέτα. Αν ανοίξει μόνο το `launch.json`, πάτησε **F5**.

Όταν σταματήσει στη `main()`, η φόρτωση έχει πετύχει. Πάτησε ξανά **F5** για να συνεχίσει η εκτέλεση.

Στείλε μου τι εμφανίζεται μετά την επιλογή.

## 2026-11-23T18:13:05.000Z — 01a2099c-919b-7273-9b94-263e63aa27f9

### Χρήστης

Οreatora φαίνεται έχω κάνει και upgrade. Οπότε πάμε στα επόμενα βήματα


### Assistant — ιστορική απάντηση

Πάμε να επιβεβαιώσουμε ότι **φορτώνεται και εκτελείται κώδικας στην πλακέτα**.

1. Πάτησε **F5** με επιλεγμένο το **STM32 Launch STLink GDB Server**.
2. Αν σταματήσει στη `main()`, έχει συνδεθεί ο debugger και έχει φορτωθεί το πρόγραμμα.
3. Πάτησε ξανά **F5** για να συνεχίσει.

**Επόμενος στόχος: να αναβοσβήνει ένα LED.** Μετά θα προσθέσουμε σειριακή έξοδο και, στη συνέχεια, έναν αλγόριθμο PQClean.

Για να σου δώσω τη σωστή αλλαγή LED για το δικό σου project, άνοιξε το **`Core/Src/main.c`** και στείλε μου:

- Τη συνάρτηση `main()`, μαζί με το `while (1)`.
- Τη συνάρτηση `MX_GPIO_Init()`.

Έτσι θα χρησιμοποιήσουμε τις ρυθμίσεις και τα ονόματα ακροδεκτών που υπάρχουν ήδη.

## 2026-11-23T18:15:53.000Z — 01a2099f-2023-7663-910c-3a0cbf521693

### Χρήστης

Debug: 1261 94054 gdb_server.c:400 gdb_log_outgoing_packet(): [STM32H753ZIT6.cm7] {1} sending packet: $O#4f Συνεχόμενα βάζω, βγάζει αυτό το μήνυμα, οπότε να το κάνω terminate, έχει κάποιο λόγο να το χρησιμοποιώ αυτό; Μπορείς να βρεις το φάκελο και να δεις τη main που τρέχει


### Assistant — ιστορική απάντηση

Ναι, πάτησε **Stop / Terminate**.

Το μήνυμα είναι **καταγραφή επικοινωνίας του OpenOCD με τον debugger**, όχι από μόνο του σφάλμα της `main()`. [Τεκμηρίωση OpenOCD](https://openocd.org/doc/html/Running.html)

Ο debugger χρησιμεύει για να σταματάς σε συγκεκριμένες γραμμές, να εκτελείς βήμα βήμα και να βλέπεις μεταβλητές. **Δεν χρειάζεται να παραμένει ανοιχτός για κανονική εκτέλεση.** Αν έχει γραφτεί το πρόγραμμα στη Flash, μετά το Stop μπορείς να πατήσεις το κουμπί **RESET** της πλακέτας για να ξεκινήσει ξανά.

Για τη `main.c`, δοκίμασα να διαβάσω:
```text
C:\Users\Alligator\Documents\Masters\thesis\STM32_VSCODE_TEST\Core\Src\main.c
```
αλλά το εργαλείο ανάγνωσης απέτυχε πριν αποκτήσει πρόσβαση στο αρχείο. **Δεν έχω δει ακόμη τον κώδικα.** Σύρε εδώ τη `main.c` ως συνημμένο για να την ελέγξω. Δεν χρειάζεται να αντιγράψεις όλο το project.

## 2026-11-23T18:17:07.000Z — 01a209a0-41b1-79a1-b20d-b1fc21917899

### Χρήστης

Γιατί στο προηγούμενο chat μπορούσα να σου έχω πρόσβαση και τώρα δεν μπορείς να έχεις πρόσβαση;


### Assistant — ιστορική απάντηση

**Δεν διαπίστωσα ότι λείπει η πρόσβαση στον φάκελό σου.** Απέτυχε το εργαλείο που χρησιμοποίησα για ανάγνωση, πριν καν ανοίξει τη `main.c`. Η προηγούμενη διατύπωσή μου ήταν ανακριβής.

Υπάρχει εναλλακτική ανάγνωση μέσω PowerShell, αλλά στο ιστορικό σου γράφεις: **«Μην τρέχεις shell commands […] εσύ»**. Γι’ αυτό απέφυγα αυτή τη διαδρομή.

Δεν μπορώ να ξέρω τι εργαλεία χρησιμοποιούσε το προηγούμενο chat. Εδώ το πρόβλημα ήταν **αστοχία του συγκεκριμένου εργαλείου**, όχι επιβεβαιωμένη απαγόρευση πρόσβασης. Το αίτημά μου να ανεβάσεις το αρχείο ήταν πρόωρο.

## 2026-11-23T18:18:41.000Z — 01a209a1-b34d-7512-8bf2-a7170ab24198

### Χρήστης


# Applications mentioned by the user:

<appshot app="Visual Studio Code" bundle-identifier="process:C:\Users\Alligator\AppData\Local\Programs\Microsoft VS Code\Code.exe" image="Visual Studio Code Appshot 2026-11-23T18-18-32.729Z.jpg">
Window: "", App: Code.
0 window main.c - STM32_VSCODE_TEST - Visual Studio Code Secondary Actions: Raise
	1 region main.c - STM32_VSCODE_TEST - Visual Studio Code
		2 region
			3 button Minimize
			4 button Restore
			5 button Close

</appshot>

## My request:



### Assistant — ιστορική απάντηση

Στην εικόνα φαίνεται ότι **το ST-LINK αναγνωρίζεται** κάτω αριστερά. Τα μηνύματα στην κονσόλα είναι καταγραφές του debugger.

Η `main.c` είναι ανοιχτή, αλλά βλέπουμε τις συναρτήσεις `BSP_PB_Callback()` και `Error_Handler()`. **Αυτό δεν σημαίνει ότι το πρόγραμμα έχει μπει σε σφάλμα** — δεν φαίνεται δείκτης παύσης εκτέλεσης εκεί.

Για να δούμε τι κάνει το πρόγραμμα:

1. Κάνε κλικ μέσα στον κώδικα.
2. Πάτησε **Ctrl+F**, γράψε **`int main`** και πάτησε **Esc**.
3. Στείλε το τμήμα από εκεί μέχρι και το **`while (1)`**, μαζί με το περιεχόμενό του.

Με αυτό θα μπορέσουμε να δούμε τι εκτελεί και να προσθέσουμε τη δοκιμή LED.

## 2026-11-23T18:20:28.000Z — 01a209a3-52f3-7ee2-935d-9e41d8982693

### Χρήστης

Λοιπόν, τώρα που έχεις πρόσβαση στον κώδικά μου και στο φάκελο αυτό, θέλω να μου πεις τι γράφει αυτή η main.


### Assistant — ιστορική απάντηση

Διάβασα τη `main.c`. Είναι ένα **δοκιμαστικό πρόγραμμα για LED, κουμπί και σειριακή επικοινωνία**.

Με την εκκίνηση:

1. Ρυθμίζει την προστασία μνήμης, αρχικοποιεί τη βιβλιοθήκη HAL και το ρολόι του μικροελεγκτή.
2. Αρχικοποιεί τα **πράσινο, κίτρινο και κόκκινο LED**.
3. Ρυθμίζει το κουμπί **USER** ώστε το πάτημά του να προκαλεί διακοπή.
4. Ρυθμίζει τη σειριακή **COM1 σε 115200 baud, 8 bits δεδομένων, 1 stop bit, χωρίς parity**.
5. Καλεί:
   ```c
   printf("Welcome to STM32 world !\n\r");
   ```
6. **Ανάβει και τα τρία LED.**

Μετά εκτελεί συνεχώς το `while (1)`. Κάθε φορά που πατάς το **USER**, η `BSP_PB_Callback()` καταγράφει το πάτημα και ο βρόχος αλλάζει την κατάσταση και των τριών LED:

```c
BSP_LED_Toggle(LED_GREEN);
BSP_LED_Toggle(LED_YELLOW);
BSP_LED_Toggle(LED_RED);
```

Δηλαδή: **ξεκινούν αναμμένα → πατάς USER, σβήνουν → ξαναπατάς, ανάβουν**. Δεν αναβοσβήνουν αυτόματα.

Η `Error_Handler()` απενεργοποιεί τις διακοπές και μένει σε ατέρμονο βρόχο αν αποτύχει κάποια από τις αρχικοποιήσεις που ελέγχονται.

**Δοκίμασε τώρα το κουμπί USER.** Αν αλλάζουν τα LED όπως παραπάνω, έχουμε μια πρακτική ένδειξη ότι εκτελείται αυτό το πρόγραμμα. Δεν περιέχει ακόμη κώδικα PQClean ή benchmarks.



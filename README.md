# PQC-Sign-MCU

PQClean signature tests for a Windows host and a NUCLEO-H753ZI (Cortex-M7).
The two targets share the API adapter and the portable PQClean implementations.

## Layout

```text
code/
  host/
    Makefile                   GNU Make targets for PC
    signatures/main.c          Correctness tests
    benchmark/                 Windows runner and QueryPerformanceCounter helpers
    falcon512/                 Original demo with its hex helpers
  common/signature_api.h       Shared PQClean API adapter
  firmware/nucleo-h753zi/      CubeMX project, CMake presets, platform and drivers
  scripts/                     Board runner, host analysis and plots
external/PQClean/              Shared library checkout
results/
  host/                        Raw PC measurements
  nucleo-h753zi/
    Debug/                     Historical board CSV files
    Release-O0/<run_id>/       Memory, timings and per-variant logs
    Release-O2/                Reserved for future measurements
  analysis/                    Host summaries
  plots/                       Host figures
docs/                          Thesis notes
build/host/<algorithm>/        Generated host files (ignored)
```

Keep the [PQClean checkout](external/PQClean/README.md) at `external/PQClean`.
The local [thesis notes](docs/Thesis%20Notes%20ChatGPT%20Notes.md) document the experiments.

## NUCLEO-H753ZI

Open `NUCLEO-H753ZI.code-workspace` in the parent folder. For CubeMX, open
[the .ioc file](code/firmware/nucleo-h753zi/nucleo-h753zi.ioc). After moving a
project, configure a fresh build directory to avoid stale absolute paths.

From the VS Code terminal in `code/firmware/nucleo-h753zi`, list presets or
build without touching the board. The runner uses Release with `-O0 -g0` in
`build/<algorithm>-release-O0`. The regular Release preset still uses `-Os`.

```powershell
python ../../scripts/run_release.py --list
python ../../scripts/run_release.py ml-dsa-44 --build-only
```

For a board run, close Serial Monitor first. The next command flashes the
connected board for each variant and captures its UART output at 115200 baud.
It uses pyserial and the local `Flash STM32` task in `.vscode/tasks.json`.
Replace COM12 with the ST-LINK virtual port. Use `--resume <run_id>` with
`--all --port` to copy completed results into a new run and finish the rest.

```powershell
python ../../scripts/run_release.py --all --port COM12
```

See [board tests](code/firmware/nucleo-h753zi/BOARD_TESTS.md) and the
[complete Release -O0 run](results/nucleo-h753zi/Release-O0/20261219_171415_608330/timings.csv).
The stack entry in `memory.csv` is a linker reservation. The runtime peak is unknown.

## PC prerequisites

Use GCC, GNU Make, and GNU Binutils (`ar`) from a compatible toolchain.
On Windows, use MinGW-w64/MSYS2; GNU Make may be named `mingw32-make`.
On Linux, run the same commands using the native development tools.
Run the commands below from the repository root. The `-C code/host` option selects the PC Makefile.

Verify the installed tools in your terminal:

```sh
gcc --version
make --version
ar --version
```

If Make is named `mingw32-make`, substitute that name below. No additional
cryptographic library download is needed for these tests.

## Build and test

```sh
make -C code/host test                                 # Default: Falcon-512
make -C code/host test ALGORITHM=ml-dsa-44
make -C code/host test ALGORITHM=sphincs-shake-128f-simple
make -C code/host test ALGORITHM=sphincs-sha2-128f-simple
make -C code/host list                                 # All supported algorithm names
```

Use the directory names in `external/PQClean/crypto_sign/` as `ALGORITHM`:

| Family | Supported variants |
| --- | --- |
| Falcon | falcon-512, falcon-1024, falcon-padded-512, falcon-padded-1024 |
| ML-DSA | ml-dsa-44, ml-dsa-65, ml-dsa-87 |
| SPHINCS+ SHA-2 | sphincs-sha2-{128,192,256}{f,s}-simple |
| SPHINCS+ SHAKE | sphincs-shake-{128,192,256}{f,s}-simple |

Braces in the table abbreviate the names; use an actual name in commands.
`make -C code/host test-all` builds and runs all 19 variants. SPHINCS+ `s` variants can take
substantially longer; start with the individual commands above.

Other targets:

```sh
make -C code/host ALGORITHM=ml-dsa-44                   # Build without running
make -C code/host lib ALGORITHM=ml-dsa-44               # Algorithm archive only
make -C code/host clean ALGORITHM=ml-dsa-44             # Clean only that variant
```

Each variant has an isolated directory under `build/host/`, containing
`signature_test` (`signature_test.exe` on Windows), a library archive,
objects, and generated header dependencies. Archives contain algorithm code;
applications must also provide the required common hash and randomness code.
The Makefile links these dependencies into the desktop executable.
Windows builds also link Advapi32 for the vendored randomness implementation.

The default flags are `-O2 -std=c99 -Wall -Wextra`. Compiler tools and flags can
be overridden on the make command line. Clean the selected variant before
changing its compiler or flags. Avoid running concurrent builds of the same
variant into the same directory.

## Windows 11 host baseline

Run one implementation at a time. The current runner records key generation,
detached signing, and valid-signature verification in microseconds using Windows
`QueryPerformanceCounter`, plus public/secret key and actual signature sizes.

From PowerShell in the repository root, add the installed MSYS2 tools to the
current terminal's PATH, then build and run:

```powershell
$env:Path = "C:\msys64\ucrt64\bin;$env:Path"
mingw32-make -C code/host benchmark-build ALGORITHM=falcon-512
.\build\host\falcon-512\signature_benchmark.exe
```

There are no runtime arguments. Every run uses **100 measured iterations** and
**3 warmup iterations per payload**, for **32, 128, 256, and 512-byte messages**.
These are synthetic message sizes; this benchmark does not send TCP/UDP traffic.
`mingw32-make -C code/host benchmark ALGORITHM=ml-dsa-44` builds and runs directly.

Each run creates a new CSV with **400 rows** under `results/host/<algorithm>/`, e.g.
`benchmark_falcon-512_20261119_153045_123_0.csv`. The filename uses local date/time
(including milliseconds) and a suffix for collisions. Earlier files are never
overwritten. The output path is printed to stderr. Run from the repository root.
The results directory is created automatically. These raw CSVs are kept separate
from build files for analysis with Python.

Each iteration generates fresh keys, signs, and verifies. Warmup is discarded.
The C runner writes raw samples after measurement; the Python script calculates
summary statistics separately.
The `keygen_us`, `sign_us`, and `verify_us` columns include randomness requested
inside PQClean, timer overhead and Windows scheduling delays.

Keep compiler flags and power settings consistent. Record CPU,
compiler version, flags and project/PQClean revisions alongside
results. Run without the debugger. Clean the variant before changing flags.

Still required for Step 3: define and measure RAM usage, host code footprint,
and energy consumption. The runner does not measure these yet. For the host,
record code footprint as such; do not label executable file size as MCU Flash.
See the separate board memory reports for MCU Flash.

If Make fails with `readdir .: Invalid argument` in the Greek directory path,
use this PowerShell command after setting PATH as above:

```powershell
cmd /c 'for %I in (.) do @cd /d "%~sI" && mingw32-make -C code/host benchmark ALGORITHM=falcon-512'
```

This requires Windows short names; otherwise use a checkout in an ASCII-only path.

## Analyze benchmark results

With Python 3.9 or newer installed, run:

```powershell
python code/scripts/analyze_benchmarks.py
```

No extra packages or arguments are required. The script reads all raw benchmark
CSVs in `results/host/<algorithm>/` and creates a new timestamped summary CSV in
`results/analysis/`. Paths are resolved relative to the script's project directory.
Raw files are never modified, and different runs are summarized separately.

Each summary row identifies the source CSV, implementation, payload and metric.
It reports count, min, median, mean, sample standard deviation (`stdev`, denominator
`n-1`) and max for keygen, signing, verification (microseconds) and signature size
(bytes). Key sizes and signature capacity are carried through from the source.
Invalid or incomplete runs stop analysis with an error rather than producing a
partial summary. Each payload must have iterations 1..100 exactly once.

## Plot benchmark results

Install [Matplotlib](https://matplotlib.org/stable/users/installing/index.html)
once, then generate the graphs:

```powershell
python -m pip install matplotlib
python code/scripts/plot_benchmarks.py
```

The script reads the original CSVs using the same validation as the analysis
script. Each execution creates a new `results/plots/<timestamp>/` directory with
five PNGs: keygen/sign/verify boxplots and sign/verify median curves. Every payload
has 100 samples. Colors identify algorithms; hatches and line styles distinguish
runs of the same algorithm. Legend timestamps identify the source CSVs. Runs are
never pooled and outliers are retained. Boxplot whiskers end at the most extreme
samples within 1.5 IQR of each box. A logarithmic time axis is used when all
plotted values are positive; otherwise the axis is linear.

## Test coverage

For each selected implementation, the shared runner:

1. Generates a key pair.
2. Signs and verifies messages of 0, 1, 32, and 1024 bytes (including binary data).
3. Checks the signature length against the API capacity.
4. Requires rejection of a changed message, a changed signature, and a
   truncated signature for each message size.

Success prints `PASS: all checks completed` and returns exit status zero.
A failed check prints `FAIL` and returns a nonzero status. The runner does not
print secret keys. ML-DSA uses its no-context API. These are randomized smoke
checks, not official known-answer tests, exhaustive validation, or benchmarks.
The original Falcon demo still prints keys if built separately.

The test wiring has been checked against all 19 API headers. Compilation and
runtime verification require running the commands with the PC toolchain.

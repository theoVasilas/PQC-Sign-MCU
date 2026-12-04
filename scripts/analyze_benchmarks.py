"""Summarize raw host benchmark CSVs using only the Python standard library."""

import csv
import math
import statistics
import sys
from collections import defaultdict
from datetime import datetime
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
INPUT_DIRECTORY = PROJECT_ROOT / "results" / "host"
OUTPUT_DIRECTORY = PROJECT_ROOT / "results" / "analysis"
PAYLOADS = {32, 128, 256, 512}
ITERATIONS = 100
METRICS = {
    "keygen_us": "us",
    "sign_us": "us",
    "verify_us": "us",
    "signature_bytes": "bytes",
}


def read_samples(path):
    """Read one complete run, rejecting missing or invalid measurements."""
    groups = defaultdict(list)
    required = {
        "implementation", "iteration", "message_bytes", "public_key_bytes",
        "secret_key_bytes", "signature_capacity_bytes", *METRICS,
    }

    with path.open(newline="", encoding="utf-8-sig") as source:
        reader = csv.DictReader(source)
        if not required.issubset(reader.fieldnames or []):
            raise ValueError(f"{path.name}: missing benchmark columns")

        for line_number, row in enumerate(reader, start=2):
            try:
                sample = {metric: float(row[metric]) for metric in METRICS}
                sample["iteration"] = int(row["iteration"])
                for field in ("public_key_bytes", "secret_key_bytes",
                              "signature_capacity_bytes"):
                    sample[field] = int(row[field])

                implementation = row["implementation"].strip()
                payload = int(row["message_bytes"])
                if not implementation or payload not in PAYLOADS:
                    raise ValueError("invalid implementation or payload")
                if any(not math.isfinite(sample[m]) or sample[m] < 0 for m in METRICS):
                    raise ValueError("times and sizes must be finite and nonnegative")
                if not 0 < sample["signature_bytes"] <= sample["signature_capacity_bytes"]:
                    raise ValueError("invalid signature length")
                if any(sample[field] <= 0 for field in
                       ("public_key_bytes", "secret_key_bytes", "signature_capacity_bytes")):
                    raise ValueError("invalid key size or signature capacity")

                groups[implementation, payload].append(sample)
            except (TypeError, ValueError) as error:
                raise ValueError(f"{path.name}, line {line_number}: {error}") from error

    if len(groups) != len(PAYLOADS) or {p for _, p in groups} != PAYLOADS:
        raise ValueError(f"{path.name}: expected all four payloads in one run")

    for (implementation, payload), samples in groups.items():
        iterations = sorted(sample["iteration"] for sample in samples)
        if iterations != list(range(1, ITERATIONS + 1)):
            raise ValueError(f"{path.name}: payload {payload} needs iterations 1..100 exactly once")
        for field in ("public_key_bytes", "secret_key_bytes", "signature_capacity_bytes"):
            if len({sample[field] for sample in samples}) != 1:
                raise ValueError(f"{path.name}: inconsistent {field} for payload {payload}")

    if len({implementation for implementation, _ in groups}) != 1:
        raise ValueError(f"{path.name}: mixed implementations in one run")

    return groups


def summarize(path):
    """Keep each source run and payload separate in the summary."""
    rows = []
    for (implementation, payload), samples in sorted(read_samples(path).items()):
        for metric, unit in METRICS.items():
            values = [sample[metric] for sample in samples]
            rows.append({
                "source_csv": path.relative_to(PROJECT_ROOT).as_posix(),
                "implementation": implementation,
                "message_bytes": payload,
                "public_key_bytes": samples[0]["public_key_bytes"],
                "secret_key_bytes": samples[0]["secret_key_bytes"],
                "signature_capacity_bytes": samples[0]["signature_capacity_bytes"],
                "metric": metric,
                "unit": unit,
                "samples": len(values),
                "min": min(values),
                "median": statistics.median(values),
                "mean": statistics.mean(values),
                "stdev": statistics.stdev(values),
                "max": max(values),
            })
    return rows


def main():
    # ---------- Read and summarize ----------
    paths = sorted(INPUT_DIRECTORY.glob("*/benchmark_*.csv"))
    if not paths:
        print(f"No benchmark CSV files found in {INPUT_DIRECTORY}", file=sys.stderr)
        return 1

    try:
        rows = [row for path in paths for row in summarize(path)]



        # ---------- Write a new summary ----------
        OUTPUT_DIRECTORY.mkdir(parents=True, exist_ok=True)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
        output = OUTPUT_DIRECTORY / f"summary_{timestamp}.csv"

        with output.open("x", newline="", encoding="utf-8") as destination:
            writer = csv.DictWriter(destination, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)

    except (OSError, ValueError, csv.Error) as error:
        print(f"FAIL: {error}", file=sys.stderr)
        return 1

    print(f"Analyzed {len(paths)} runs. Summary: {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

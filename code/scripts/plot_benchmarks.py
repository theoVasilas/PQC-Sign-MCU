"""Plot host timings without pooling measurements from different runs."""

import csv
import statistics
import sys
from collections import defaultdict
from datetime import datetime

try:
    import matplotlib
except ModuleNotFoundError:
    raise SystemExit("Matplotlib is required: python -m pip install matplotlib")

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from analyze_benchmarks import INPUT_DIRECTORY, ITERATIONS, PAYLOADS, PROJECT_ROOT, read_samples

OUTPUT_DIRECTORY = PROJECT_ROOT / "results" / "plots"
PAYLOAD_BYTES = sorted(PAYLOADS)
OPERATIONS = {
    "keygen_us": "Key generation",
    "sign_us": "Signing",
    "verify_us": "Verification",
}


def load_runs():
    """Reuse the analysis script's validation of complete 400-row runs."""
    paths = sorted(INPUT_DIRECTORY.glob("*/benchmark_*.csv"))
    if not paths:
        raise ValueError(f"No benchmark CSV files found in {INPUT_DIRECTORY}")

    algorithms = sorted({path.parent.name for path in paths})
    palette = plt.get_cmap("tab20")
    color_indices = list(range(0, 20, 2)) + list(range(1, 20, 2))
    colors = {name: palette(color_indices[i % 20]) for i, name in enumerate(algorithms)}
    run_counts = defaultdict(int)
    runs = []

    for path in paths:
        groups = read_samples(path)
        implementation = next(iter(groups))[0]
        algorithm = path.parent.name
        run_index = run_counts[algorithm]
        run_counts[algorithm] += 1
        timestamp = path.stem.removeprefix(f"benchmark_{algorithm}_")
        runs.append({
            "label": f"{algorithm} | {timestamp}",
            "color": colors[algorithm],
            "hatch": ("", "//", "xx", "..")[run_index % 4],
            "linestyle": ("-", "--", ":", "-.")[run_index % 4],
            "samples": [groups[implementation, payload] for payload in PAYLOAD_BYTES],
        })

    return runs


def save_plot(figure, axes, title, output, positive):
    """Use a log axis only when every plotted timing is strictly positive."""
    if positive:
        axes.set_yscale("log")

    axes.set_title(title, loc="left", fontsize=12, pad=14)
    axes.set_xlabel("Payload (bytes)")
    axes.set_ylabel("Elapsed time (us)" + (" — log scale" if positive else ""))
    axes.grid(axis="y", which="major", alpha=0.25)
    axes.set_axisbelow(True)
    axes.spines[["top", "right"]].set_visible(False)
    axes.legend(title="Algorithm | source run timestamp", fontsize=8,
                title_fontsize=9, loc="upper left", bbox_to_anchor=(1.02, 1))
    figure.savefig(output, dpi=200, bbox_inches="tight")
    plt.close(figure)


def plot_boxplots(runs, metric, output):
    figure, axes = plt.subplots(figsize=(12, 5.5), layout="constrained")
    width = 0.75 / len(runs)
    positive = True

    for run_index, run in enumerate(runs):
        values = [[sample[metric] for sample in group] for group in run["samples"]]
        positive = positive and all(value > 0 for group in values for value in group)
        offset = (run_index - (len(runs) - 1) / 2) * width
        boxes = axes.boxplot(
            values, positions=[index + offset for index in range(len(PAYLOAD_BYTES))],
            widths=width * 0.85, patch_artist=True, manage_ticks=False,
            medianprops={"color": "black", "linewidth": 1.3},
            flierprops={"marker": ".", "markersize": 3, "alpha": 0.6},
        )
        for box in boxes["boxes"]:
            box.set_facecolor(run["color"])
            box.set_hatch(run["hatch"])
            box.set_alpha(0.75)
        boxes["boxes"][0].set_label(run["label"])

    axes.set_xticks(range(len(PAYLOAD_BYTES)), labels=PAYLOAD_BYTES)
    axes.set_xlim(-0.6, len(PAYLOAD_BYTES) - 0.4)
    title = (f"{OPERATIONS[metric]}: {ITERATIONS} samples per payload and run\n"
             "Boxes: middle 50%; line: median; whiskers: 1.5 IQR; dots: outliers")
    save_plot(figure, axes, title, output, positive)


def plot_medians(runs, metric, output):
    figure, axes = plt.subplots(figsize=(12, 5.5), layout="constrained")
    positive = True

    for run in runs:
        medians = [statistics.median(sample[metric] for sample in group)
                   for group in run["samples"]]
        positive = positive and all(value > 0 for value in medians)
        axes.plot(PAYLOAD_BYTES, medians, marker="o", color=run["color"],
                  linestyle=run["linestyle"], label=run["label"])

    axes.set_xticks(PAYLOAD_BYTES)
    title = (f"{OPERATIONS[metric]}: median time by payload\n"
             f"One line per run; {ITERATIONS} samples per point")
    save_plot(figure, axes, title, output, positive)


def main():
    # ---------- Load all runs ----------
    try:
        runs = load_runs()



        # ---------- Create a new plot directory ----------
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
        output = OUTPUT_DIRECTORY / timestamp
        output.mkdir(parents=True, exist_ok=False)



        # ---------- Boxplots and median curves ----------
        for metric in OPERATIONS:
            plot_boxplots(runs, metric, output / f"boxplot_{metric}.png")
        for metric in ("sign_us", "verify_us"):
            plot_medians(runs, metric, output / f"median_{metric}.png")

    except (OSError, ValueError, csv.Error) as error:
        plt.close("all")
        print(f"FAIL: {error}", file=sys.stderr)
        return 1

    print(f"Plotted {len(runs)} separate runs. Five charts saved to: {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

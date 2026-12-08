"""Compare the three truss layouts using the preliminary A36 steel model."""

import argparse
import json
from math import hypot
from pathlib import Path

from height_sweep import section_at_height, size_members


def pratt_six(height):
    span = 2
    diagonal = hypot(span, height)
    ratio = diagonal / height
    return size_members((
        ("AH", diagonal, -6250 * ratio),
        ("AC", span, 12500 / height),
        ("CH", height, 2500),
        ("CD", span, 12500 / height),
        ("DH", diagonal, 3750 * ratio),
        ("HI", span, -20000 / height),
        ("DI", height, -1250),
        ("DE", span, 20000 / height),
        ("EI", diagonal, 1250 * ratio),
        ("IJ", span, -22500 / height),
    ))


def howe_four(height):
    span = 3
    diagonal = hypot(span, height)
    ratio = diagonal / height
    return size_members((
        ("AF", diagonal, -5625 * ratio),
        ("AC", span, 16875 / height),
        ("CF", height, 5625),
        ("FG", span, -16875 / height),
        ("CG", diagonal, -1875 * ratio),
        ("CD", span, 22500 / height),
    ))


def howe_members(height):
    # One center vertical per side, so DG has two copies across the bridge.
    center = size_members((("DG", height, 3750),))[0]
    return howe_four(height) + [{**center, "copies": 2}]


def comparison_weight(rows):
    return sum(row["weight_N"] * row.get("copies", 4) for row in rows) / 1000


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plot", type=Path, default=Path("layout-comparison.png"))
    parser.add_argument("--results", type=Path, default=Path("layout-comparison.json"))
    args = parser.parse_args()

    import matplotlib.pyplot as plt
    from matplotlib.ticker import MultipleLocator

    heights = [mm / 1000 for mm in range(2000, 3001)]
    cases = (
        ("4-panel Pratt", "#626b76", "--", section_at_height),
        ("6-panel Pratt", "#005ab5", "-", pratt_six),
        ("4-panel Howe", "#a54b24", "-.", howe_members),
    )
    fig, ax = plt.subplots(figsize=(8, 4.5), layout="constrained")
    results = []
    for name, color, style, members_at_height in cases:
        weights = [comparison_weight(members_at_height(h)) for h in heights]
        index = min(range(len(weights)), key=weights.__getitem__)
        height, weight = heights[index], weights[index]
        ax.plot(heights, weights, color=color, linestyle=style, linewidth=2, label=name)
        ax.scatter(height, weight, color=color, s=30, zorder=4)
        results.append({
            "name": name,
            "height_m": height,
            "weight_kN": round(weight, 4),
            "members": members_at_height(height),
        })

    ax.set(xlabel="Truss height (m)", ylabel="Total truss member weight (kN)",
           title="Four- and six-panel truss comparison")
    ax.xaxis.set_major_locator(MultipleLocator(0.2))
    ax.grid(axis="y", color="#e1e1e1")
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(frameon=False, loc="best")
    fig.savefig(args.plot, dpi=180)
    plt.close(fig)
    args.results.write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

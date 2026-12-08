"""Calculate and plot the weight of the four-panel steel Pratt truss."""

import argparse
import json
from math import hypot, pi, sqrt
from pathlib import Path

E = 200e9         # Pa
RHO = 7860        # kg/m³
G = 9.81          # m/s²
SIGMA_Y = 250e6   # Pa
SAFETY_FACTOR = 2
MULTIPLIER = 4    # Two mirrored halves and two longitudinal trusses


def section_at_height(height):
    """Return the lengths, signed forces, and sizes for one half of one side."""
    diagonal = hypot(3, height)
    members = (
        ("AF", diagonal, -5625 * diagonal / height),
        ("AC", 3, 16875 / height),
        ("CD", 3, 16875 / height),
        ("CF", height, 3750),
        ("DF", diagonal, 1875 * diagonal / height),
        ("FG", 3, -22500 / height),
    )
    return size_members(members)


def size_members(members):
    """Size solid steel rods from lengths (m) and signed axial forces (N)."""
    rows = []
    for member, length, force in members:
        design_force = SAFETY_FACTOR * abs(force)
        yielding = sqrt(4 * design_force / (pi * SIGMA_Y))
        buckling = None
        if force < 0:
            buckling = (64 * design_force * length**2 / (pi**3 * E)) ** 0.25
        diameter = max(buckling, yielding) if buckling is not None else yielding
        weight = pi * diameter**2 / 4 * length * RHO * G
        rows.append({
            "member": member,
            "length_m": length,
            "force_kN": force / 1000,
            "buckling_mm": buckling * 1000 if buckling is not None else None,
            "yield_mm": yielding * 1000,
            "diameter_mm": diameter * 1000,
            "weight_N": weight,
        })
    return rows


def total_weight(rows):
    return MULTIPLIER * sum(row["weight_N"] for row in rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plot", type=Path, default=Path("height-sweep.png"))
    parser.add_argument("--results", type=Path, default=Path("height-sweep.json"))
    args = parser.parse_args()

    # The course brief permits 2.0–3.0 m. Sample at 1 mm intervals.
    heights = [millimeters / 1000 for millimeters in range(2000, 3001)]
    weights = [total_weight(section_at_height(height)) / 1000 for height in heights]
    best = min(range(len(weights)), key=weights.__getitem__)
    height, weight = heights[best], weights[best]
    rows = section_at_height(height)
    args.results.write_text(json.dumps({
        "height_m": height,
        "weight_kN": round(weight, 4),
        "members": [
            {key: round(value, 4) if isinstance(value, float) else value
             for key, value in row.items()}
            for row in rows
        ],
    }, indent=2) + "\n", encoding="utf-8")

    import matplotlib.pyplot as plt

    fig, ax = plt.subplots(figsize=(8, 4.5), layout="constrained")
    ax.plot(heights, weights, color="#005ab5", linewidth=2)
    ax.scatter(height, weight, color="#005ab5", zorder=3)
    ax.annotate(f"{height:.3f} m · {weight:.3f} kN",
                (height, weight), xytext=(10, 24), textcoords="offset points")
    ax.set(xlabel="Truss height (m)", ylabel="Total truss weight (kN)",
           title="Four-panel Pratt truss · ASTM A36 steel")
    ax.grid(axis="y", color="#e1e1e1")
    ax.spines[["top", "right"]].set_visible(False)
    fig.savefig(args.plot, dpi=180)
    plt.close(fig)


if __name__ == "__main__":
    main()

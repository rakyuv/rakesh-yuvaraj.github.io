#!/usr/bin/env python3
"""Plot Reims half-marathon results: pace (left axis) and finish time (right axis) by year."""
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

# Distance used to link the two axes. Your paces imply ~21.4 km (GPS distance),
# so this keeps the two curves aligned.
DISTANCE_KM = 21.4

# Finished races: year -> (finish time h:mm:ss, pace m:ss per km)
RACES = {
    2023: ("2:26:51", "6:52"),
    2024: ("2:09:53", "6:04"),
    2025: ("2:01:41", "5:41"),
    2026: ("2:06:03", "5:53"),
}

# Future races, drawn as dashed markers. Add years here as you plan them.
FUTURE = [2027, 2028]

X_START, X_END = 2022.5, max(FUTURE + [max(RACES)]) + 0.5
PACE_RANGE = (5.4, 7.2)  # min/km, fastest at top


def time_to_minutes(hms: str) -> float:
    h, m, s = (float(p) for p in hms.split(":"))
    return h * 60 + m + s / 60


def pace_to_minutes(mss: str) -> float:
    m, s = (int(p) for p in mss.split(":"))
    return m + s / 60


def fmt_pace(v, _):
    minutes, seconds = int(v), round((v - int(v)) * 60)
    return f"{minutes}:{seconds:02d}"


def fmt_time(v, _):
    return f"{int(v // 60)}:{int(v % 60):02d}:00"


def main():
    years = sorted(RACES)
    paces = [pace_to_minutes(RACES[y][1]) for y in years]
    times = [time_to_minutes(RACES[y][0]) for y in years]

    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax2 = ax.twinx()

    # Left axis: pace (inverted, so faster is higher)
    pace_line, = ax.plot(years, paces, "o-", color="#1f77b4", label="Pace (min/km)")
    ax.set_ylim(PACE_RANGE[1], PACE_RANGE[0])
    ax.yaxis.set_major_formatter(FuncFormatter(fmt_pace))
    ax.set_ylabel("Pace (min/km)")

    # Right axis: finish time, scaled so it matches the left axis via DISTANCE_KM
    time_line, = ax2.plot(years, times, "s-", color="#d62728", label="Finish time")
    ax2.set_ylim(PACE_RANGE[1] * DISTANCE_KM, PACE_RANGE[0] * DISTANCE_KM)
    ax2.yaxis.set_major_formatter(FuncFormatter(fmt_time))
    ax2.set_ylabel("Finish time (h:mm)")

    # Future: dashed vertical lines and hollow markers
    for y in FUTURE:
        ax.axvline(y, linestyle="--", color="grey", alpha=0.6)
        ax.text(y, PACE_RANGE[0] + 0.05, "planned", ha="center", va="top",
                color="grey", fontsize=8)

    ax.set_xlim(X_START, X_END)
    ax.set_xticks(range(2023, int(X_END) + 1))
    ax.set_xlabel("Year")
    ax.set_title("Reims Half Marathon")
    ax.grid(axis="y", alpha=0.3)

    ax.legend(handles=[pace_line, time_line], loc="lower left", frameon=False)
    fig.tight_layout()

    out = Path(__file__).resolve().parent.parent / "assets" / "img" / "running.svg"
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, format="svg", bbox_inches="tight", transparent=True)
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()

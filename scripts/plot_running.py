#!/usr/bin/env python3
"""Plot Reims half-marathon results: pace (left axis) and finish time (right axis) by year."""
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

# Match the site's body font (serif stack in style.css)
mpl.rcParams.update({
    "font.family": "serif",
    "font.serif": ["Iowan Old Style", "Palatino", "Georgia", "DejaVu Serif"],
    "svg.fonttype": "none",   # keep text as text so the browser applies the font
})

# Sizes in points. The browser shows 1pt as 4/3 px, so 15pt is about 20px,
# the body size in style.css.
BASE = 15
TICK = 14
TITLE = 17

# Figure width 640px = 40rem column at 16px/rem, so it displays at native size.
FIG_W_IN = 640 / 96
FIG_H_IN = 4.2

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

PACE_RANGE = (5.4, 7.2)  # min/km, fastest at top

FIRST_YEAR = min(RACES)
LAST_YEAR = max(RACES)
X_START = FIRST_YEAR - 0.5
X_END = LAST_YEAR + 2.5          # room to the right for the future
SOLID_END = LAST_YEAR + 0.5      # axis is solid up to here, dashed after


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

    fig, ax = plt.subplots(figsize=(FIG_W_IN, FIG_H_IN))
    ax2 = ax.twinx()

    # Left axis: pace (inverted, so faster is higher)
    pace_line, = ax.plot(years, paces, "o-", color="#1f77b4", label="Pace (min/km)")
    ax.set_ylim(PACE_RANGE[1], PACE_RANGE[0])
    ax.yaxis.set_major_formatter(FuncFormatter(fmt_pace))
    ax.set_ylabel("Pace (min/km)", fontsize=BASE)

    # Right axis: finish time, scaled to match the left axis via DISTANCE_KM
    time_line, = ax2.plot(years, times, "s-", color="#d62728", label="Finish time")
    ax2.set_ylim(PACE_RANGE[1] * DISTANCE_KM, PACE_RANGE[0] * DISTANCE_KM)
    ax2.yaxis.set_major_formatter(FuncFormatter(fmt_time))
    ax2.set_ylabel("Finish time (h:mm)", fontsize=BASE)

    # X axis: extends into the future, with ticks only for past races
    ax.set_xlim(X_START, X_END)
    ax.set_xticks(years)
    ax.set_xlabel("Year", fontsize=BASE)
    ax.set_title("Reims Half Marathon", fontsize=TITLE)

    # Solid spine up to SOLID_END, then a dashed continuation to the right edge
    ax.spines["bottom"].set_bounds(X_START, SOLID_END)
    ax.plot([SOLID_END, X_END], [0, 0], transform=ax.get_xaxis_transform(),
            color="black", linestyle="--", linewidth=0.8, clip_on=False)

    ax.tick_params(labelsize=TICK)
    ax2.tick_params(labelsize=TICK)
    ax.grid(axis="y", alpha=0.3)

    # ax.legend(handles=[pace_line, time_line], loc="lower left",
    #           frameon=False, fontsize=TICK)
    fig.tight_layout()

    out = Path(__file__).resolve().parent.parent / "assets" / "img" / "running.svg"
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, format="svg", bbox_inches="tight", transparent=True)
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()

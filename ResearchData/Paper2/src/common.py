#!/usr/bin/env python3
"""
Paper 2 — shared constants, data loading, the one statistical helper, and
figure style.

Everything every script needs lives here, so each analysis script reads
top-to-bottom as a short, plain recipe.

Data rule (the whole paper rests on it)
---------------------------------------
The IranWar.ai dataset is the source of truth. It was compiled in real time:
deaths entered it as they were released, some on the day, some later. The
paper analyses that record as it stands. Where named institutions later
published running or revised totals, those totals are themselves rows in the
same dataset (see records.py); the paper compares the two, it never "corrects"
one with the other.

Processing decisions (complete list; see docs/METHODS.md for the reasons)
-------------------------------------------------------------------------
D1. Input: the frozen v1.2 release, Days 1-170 (28 Feb - 16 Aug 2026).
D2. Deaths: the 850 `daily_casualty_report` rows (5 groups x 170 days), used
    exactly as recorded. "Iranian deaths" = Iran (civilian) + Iran (military).
D3. Strike day: a day on which the dataset's coded strike file
    (`strikes-iran.json`) records at least one US or Israeli strike location
    in Iran as active.
D4. Phases: the four phases of Paper 1 (Days 1-40, 41-129, 130-152, 153-170).
D5. Institution-reported figures: a fixed list of dataset rows (records.py),
    each checked at run time against its event id and quoted text.
"""
from __future__ import annotations

import json
import os
from datetime import date, timedelta
from pathlib import Path

import numpy as np
import pandas as pd

# --------------------------------------------------------------------------- #
# Paths
# --------------------------------------------------------------------------- #
SRC_DIR = Path(__file__).resolve().parent
PAPER_DIR = SRC_DIR.parent                      # ResearchData/Paper2
RESEARCH_DIR = PAPER_DIR.parent                 # ResearchData
DATA_DIR = PAPER_DIR / "data"
OUT_DIR = PAPER_DIR / "output"
FIG_DIR = OUT_DIR / "figures"
TAB_DIR = OUT_DIR / "tables"
NUM_DIR = OUT_DIR / "numbers"
MANUSCRIPT = PAPER_DIR / "manuscript" / "paper2_manuscript.md"
for _d in (DATA_DIR, FIG_DIR, TAB_DIR, NUM_DIR):
    _d.mkdir(parents=True, exist_ok=True)

PINNED_DATASET = RESEARCH_DIR / "releases" / "v1.2" / "iranwar_event_dataset.csv"


def dataset_path() -> Path:
    """The frozen v1.2 release (override with IRANWAR_DATASET for testing)."""
    return Path(os.environ.get("IRANWAR_DATASET", PINNED_DATASET))


# --------------------------------------------------------------------------- #
# Conflict calendar (identical to Paper 1)
# --------------------------------------------------------------------------- #
DAY0 = date(2026, 2, 27)          # Day 0 baseline; Day 1 = 28 Feb 2026
LAST_DAY = 170                    # v1.2 coverage ends 16 Aug 2026
DAYS = list(range(1, LAST_DAY + 1))
PHASES = [
    ("Major Combat", 1, 40),
    ("First Ceasefire", 41, 129),
    ("Resumption", 130, 152),
    ("Diplomatic Pause", 153, 170),
]
PHASE_ORDER = [p[0] for p in PHASES]
EARLY_END = 40                    # "the first 40 days" = Major Combat


def date_of(day: int) -> date:
    return DAY0 + timedelta(days=int(day))


def phase_of(day: int) -> str:
    for name, lo, hi in PHASES:
        if lo <= day <= hi:
            return name
    raise ValueError(day)


GROUPS = {  # dataset label -> column name
    "Iran (civilian)": "iran_civ",
    "Iran (military)": "iran_mil",
    "Lebanon (all)": "lebanon",
    "US (military)": "us_mil",
    "Israel (military)": "israel_mil",
}


def load_events() -> pd.DataFrame:
    return pd.read_csv(dataset_path(), low_memory=False)


def load_daily() -> pd.DataFrame:
    return pd.read_csv(DATA_DIR / "daily.csv")


def load_records() -> pd.DataFrame:
    return pd.read_csv(DATA_DIR / "institutional_figures.csv")


# --------------------------------------------------------------------------- #
# The one inferential tool: a difference in mean daily deaths with
# autocorrelation-robust (Newey-West) 95% confidence intervals.
# --------------------------------------------------------------------------- #
HAC_LAGS = 7  # one week


def mean_difference(y: pd.Series, group: pd.Series) -> dict:
    """Regress daily deaths on a 0/1 indicator. The slope is the difference
    in mean deaths per day (group=1 minus group=0). Standard errors are
    Newey-West (7-day window) because neighbouring days are correlated."""
    import statsmodels.api as sm

    X = sm.add_constant(group.astype(float).values)
    fit = sm.OLS(y.astype(float).values, X).fit(
        cov_type="HAC", cov_kwds={"maxlags": HAC_LAGS})
    lo, hi = fit.conf_int()[1]
    return {
        "mean_0": float(fit.params[0]),
        "mean_1": float(fit.params[0] + fit.params[1]),
        "diff": float(fit.params[1]),
        "ci_lo": float(lo),
        "ci_hi": float(hi),
        "p": float(fit.pvalues[1]),
        "n_0": int((group == 0).sum()),
        "n_1": int((group == 1).sum()),
    }


# --------------------------------------------------------------------------- #
# Number formatting (the manuscript uses exactly these strings) and the
# numbers ledger that 04_render_and_check.py asserts against the text.
# --------------------------------------------------------------------------- #
def fint(x) -> str:
    """Integer with thousands separator: 6213 -> '6,213'."""
    return f"{int(round(float(x))):,}"


def f1(x) -> str:
    return f"{float(x):.1f}"


def pct(x, nd=1) -> str:
    """Proportion -> percent string: 0.7957 -> '79.6%'."""
    return f"{100 * float(x):.{nd}f}%"


def fp(p: float) -> str:
    """APA-style p-value string."""
    return "p < .001" if p < 0.001 else f"p = {p:.3f}".replace("0.", ".")


def write_numbers(name: str, numbers: dict) -> None:
    """Every number quoted in the manuscript is written here as the exact
    string that must appear in the text."""
    path = NUM_DIR / f"{name}.json"
    path.write_text(json.dumps(numbers, indent=2, ensure_ascii=False) + "\n")
    print(f"  wrote output/numbers/{name}.json ({len(numbers)} numbers)")


# --------------------------------------------------------------------------- #
# Figure style: Okabe-Ito colour-blind-safe palette, print-ready.
# --------------------------------------------------------------------------- #
C_IRAN = "#0072B2"      # blue
C_LEB = "#D55E00"       # vermilion
C_OTHER = "#7F7F7F"     # grey (US + Israeli military)
C_HEALTH = "#009E73"    # green
C_WATER = "#56B4E9"     # sky
C_SCEN = "#E69F00"      # orange (scenarios)
C_INK = "#222222"
EARLY_SHADE = "#F0F0F0"


def apply_style() -> None:
    import matplotlib as mpl
    mpl.rcParams.update({
        "figure.dpi": 110,
        "savefig.dpi": 300,
        "font.size": 8,
        "font.family": "DejaVu Sans",
        "axes.titlesize": 9,
        "axes.titleweight": "bold",
        "axes.titlelocation": "left",
        "axes.labelsize": 8,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.edgecolor": "#444444",
        "axes.grid": True,
        "axes.grid.axis": "y",
        "grid.color": "#DDDDDD",
        "grid.linewidth": 0.6,
        "legend.frameon": False,
        "legend.fontsize": 7.2,
        "xtick.labelsize": 7.2,
        "ytick.labelsize": 7.2,
        "svg.hashsalt": "paper2",       # deterministic SVG ids
        "pdf.fonttype": 42,
    })


def mark_early(ax) -> None:
    """Shade Days 1-40 (Major Combat) and draw phase boundaries."""
    ax.axvspan(0.5, EARLY_END + 0.5, color=EARLY_SHADE, zorder=0, lw=0)
    for _, lo, _ in PHASES[1:]:
        ax.axvline(lo - 0.5, color="#BBBBBB", lw=0.7, ls=":", zorder=1)


def savefig(fig, name: str) -> None:
    """PNG (300 dpi, for the manuscript) + PDF (vector, for the journal).
    Metadata dates are stripped so files are byte-reproducible."""
    fig.savefig(FIG_DIR / f"{name}.png", bbox_inches="tight",
                metadata={"Software": None})
    fig.savefig(FIG_DIR / f"{name}.pdf", bbox_inches="tight",
                metadata={"CreationDate": None, "ModDate": None,
                          "Producer": None, "Creator": None})
    print(f"  wrote output/figures/{name}.png (+.pdf)")

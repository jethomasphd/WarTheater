#!/usr/bin/env python3
"""
Why the v3 draft's Finding 2 was dropped — a reproducible audit.

The draft claimed that "as facility damage accumulated, each additional strike
was associated with more civilian deaths", based on a strike x damage
interaction (HAC p = .006). The damage variable was a straight-line curve drawn
through three reported figures (31 on Day 15, 307 on Day 39, 309 on Day 170),
so it is a fixed function of the calendar: it rises over Days 1-39 and is flat
afterwards. This script refits the draft's model and then swaps the curve for
two plain alternatives that carry the same time information.

Run from this folder:  python3 check_draft_finding2.py
Uses the archived v2 panel builder (identical to the draft's), frozen v1.2 data.
"""
import sys
import warnings
from pathlib import Path

import statsmodels.formula.api as smf

warnings.filterwarnings("ignore")
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "v2_three_findings" / "src"))
from util import build_panel  # noqa: E402

p = build_panel().reset_index()
p["s_c"] = p.strikes - p.strikes.mean()
p["dmg_c"] = p.facil_damage_pct - p.facil_damage_pct.mean()
p["late"] = (p.day >= 40).astype(int)


def fit(formula, data, term, label):
    m = smf.ols(formula, data).fit(cov_type="HAC", cov_kwds={"maxlags": 7})
    print(f"{label:<58} b = {m.params[term]:+.4f}  HAC p = {m.pvalues[term]:.3f}")


print("Outcome: Iranian civilian deaths per day (draft's outcome), Days 1-170\n")
fit("iran_civ ~ s_c * dmg_c", p, "s_c:dmg_c", "1. Draft model: strikes x interpolated damage curve")
fit("iran_civ ~ strikes * late", p, "strikes:late", "2. Same idea, plain split: strikes x (Day >= 40)")
fit("iran_civ ~ strikes * day", p, "strikes:day", "3. Same idea, linear time: strikes x day")
e = p[p.day <= 39]
r = e[["strikes", "iran_civ"]].corr().iloc[0, 1]
m = smf.ols("iran_civ ~ strikes", e).fit()
print(f"\n4. Within Days 1-39 (where the damage curve moves): r = {r:+.2f}, "
      f"slope = {m.params.strikes:+.2f}, p = {m.pvalues.strikes:.2f}")
print("\nConclusion: the interaction appears only with the interpolated curve; with a"
      "\nplain early/late split it vanishes, and with linear time it reverses sign.")

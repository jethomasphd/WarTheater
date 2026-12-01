#!/usr/bin/env python3
"""
Finding 1 — Killed early.

Question: when, across the 170 days, did the recorded deaths happen?

Outputs
  output/tables/table1_deaths_by_phase.csv
  output/figures/fig1_killed_early.(png|pdf)
  output/numbers/n1_timing.json
"""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from common import (C_INK, C_IRAN, C_LEB, C_OTHER, EARLY_END, LAST_DAY, PHASES,
                    TAB_DIR, apply_style, f1, fint, fp, load_daily, mark_early,
                    mean_difference, pct, savefig, write_numbers)


def day_reaching(cum_share: pd.Series, q: float) -> int:
    """First day on which the cumulative share reaches q."""
    return int(cum_share[cum_share >= q - 1e-12].index[0])


def main() -> None:
    d = load_daily().set_index("day")
    d["other"] = d.us_mil + d.israel_mil
    total = {c: d[c].sum() for c in ("all_deaths", "iran", "iran_civ", "lebanon", "other")}

    # ------------------------------------------------------------- Table 1
    rows = []
    for name, lo, hi in PHASES + [("All 170 days", 1, LAST_DAY)]:
        s = d.loc[lo:hi]
        rows.append({
            "Phase": name,
            "Days": f"{lo}–{hi}",
            "Share of the 170 days": pct(len(s) / LAST_DAY),
            "Deaths recorded": fint(s.all_deaths.sum()),
            "Share of all deaths": pct(s.all_deaths.sum() / total["all_deaths"]),
            "Deaths per day, mean": f1(s.all_deaths.mean()),
            "Iranian deaths (share of Iran's total)":
                f"{fint(s.iran.sum())} ({pct(s.iran.sum() / total['iran'])})",
            "Lebanese deaths (share of Lebanon's total)":
                f"{fint(s.lebanon.sum())} ({pct(s.lebanon.sum() / total['lebanon'])})",
        })
    t1 = pd.DataFrame(rows)
    t1.to_csv(TAB_DIR / "table1_deaths_by_phase.csv", index=False)
    print("  wrote output/tables/table1_deaths_by_phase.csv")

    # ------------------------------------------------- the one statistical test
    early = (d.index <= EARLY_END).astype(int)
    md_all = mean_difference(d.all_deaths, pd.Series(early, index=d.index))
    md_ir = mean_difference(d.iran, pd.Series(early, index=d.index))
    md_lb = mean_difference(d.lebanon, pd.Series(early, index=d.index))

    # Cumulative shares and the day half / 80% of deaths had been recorded.
    cs_all = d.all_deaths.cumsum() / total["all_deaths"]
    cs_ir = d.iran.cumsum() / total["iran"]
    cs_lb = d.lebanon.cumsum() / total["lebanon"]
    e = d.loc[1:EARLY_END]
    peak_day = int(d.all_deaths.idxmax())

    n = {
        "early_share_days": pct(EARLY_END / LAST_DAY),
        "total_deaths": fint(total["all_deaths"]),
        "early_deaths": fint(e.all_deaths.sum()),
        "early_share_deaths": pct(e.all_deaths.sum() / total["all_deaths"]),
        "iran_total": fint(total["iran"]),
        "iran_early": fint(e.iran.sum()),
        "iran_early_share": pct(e.iran.sum() / total["iran"]),
        "iran_civ_total": fint(total["iran_civ"]),
        "iran_mil_total": fint(d.iran_mil.sum()),
        "lebanon_total": fint(total["lebanon"]),
        "lebanon_early": fint(e.lebanon.sum()),
        "lebanon_early_share": pct(e.lebanon.sum() / total["lebanon"]),
        "lebanon_after": fint(d.loc[EARLY_END + 1:].lebanon.sum()),
        "us_mil_total": fint(d.us_mil.sum()),
        "israel_mil_total": fint(d.israel_mil.sum()),
        "day_half_all": str(day_reaching(cs_all, 0.5)),
        "day_80_all": str(day_reaching(cs_all, 0.8)),
        "day_half_iran": str(day_reaching(cs_ir, 0.5)),
        "day_half_lebanon": str(day_reaching(cs_lb, 0.5)),
        "peak_day": str(peak_day),
        "peak_deaths": fint(d.all_deaths.max()),
        "peak_lebanon": fint(d.lebanon.loc[peak_day]),
        "iran_ceasefire": fint(d.loc[41:129].iran.sum()),
        "lebanon_ceasefire_per_day": f1(d.loc[41:129].lebanon.mean()),
        # mean difference, all deaths
        "all_mean_early": f1(md_all["mean_1"]),
        "all_mean_later": f1(md_all["mean_0"]),
        "all_diff": f1(md_all["diff"]),
        "all_ci": f"{f1(md_all['ci_lo'])} to {f1(md_all['ci_hi'])}",
        "all_p": fp(md_all["p"]),
        "all_ratio": f1(md_all["mean_1"] / md_all["mean_0"]),
        "iran_mean_early": f1(md_ir["mean_1"]),
        "iran_mean_later": f1(md_ir["mean_0"]),
        "iran_diff": f1(md_ir["diff"]),
        "iran_ci": f"{f1(md_ir['ci_lo'])} to {f1(md_ir['ci_hi'])}",
        "lebanon_mean_early": f1(md_lb["mean_1"]),
        "lebanon_mean_later": f1(md_lb["mean_0"]),
        "lebanon_diff": f1(md_lb["diff"]),
        "lebanon_ci": f"{f1(md_lb['ci_lo'])} to {f1(md_lb['ci_hi'])}",
        "lebanon_p": fp(md_lb["p"]),
    }
    write_numbers("n1_timing", n)

    # -------------------------------------------------------------- Figure 1
    apply_style()
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 3.0),
                               gridspec_kw={"width_ratios": [1.55, 1]})
    mark_early(a)
    x = d.index.values
    a.bar(x, d.iran, width=1.0, color=C_IRAN, label="Iran", lw=0)
    a.bar(x, d.lebanon, width=1.0, bottom=d.iran, color=C_LEB, label="Lebanon", lw=0)
    a.bar(x, d.other, width=1.0, bottom=d.iran + d.lebanon, color=C_OTHER,
          label="US and Israeli military", lw=0)
    a.set_xlim(0.5, LAST_DAY + 0.5)
    a.set_xlabel("Day of the war (Day 1 = 28 February 2026)")
    a.set_ylabel("Deaths recorded that day")
    a.set_title("A. Deaths recorded each day")
    ymax = d.all_deaths.max() * 1.12
    a.set_ylim(0, ymax)
    labels = {"Major Combat": "Major\nCombat", "First Ceasefire": "First Ceasefire",
              "Resumption": "Resump-\ntion", "Diplomatic Pause": "Pause"}
    for name, lo, hi in PHASES:
        a.text((lo + hi) / 2, ymax * 0.97, labels[name], ha="center", va="top",
               fontsize=6.5, color="#555555")
    a.legend(loc="center right", bbox_to_anchor=(1.0, 0.62))

    days_share = x / LAST_DAY
    b.plot([0, 1], [0, 1], color="#999999", lw=0.9, ls=":", label="Even pace")
    b.plot(days_share, cs_ir.values, color=C_IRAN, lw=2, label="Iran")
    b.plot(days_share, cs_lb.values, color=C_LEB, lw=2, label="Lebanon")
    b.plot(days_share, cs_all.values, color=C_INK, lw=1.4, ls="--", label="All deaths")
    b.axvline(EARLY_END / LAST_DAY, color="#BBBBBB", lw=0.8)
    b.annotate(f"Day {EARLY_END}: {n['early_share_deaths']} of all deaths\n"
               f"({n['iran_early_share']} of Iran's)",
               xy=(EARLY_END / LAST_DAY, e.all_deaths.sum() / total["all_deaths"]),
               xytext=(0.33, 0.36), fontsize=6.8,
               arrowprops=dict(arrowstyle="-", color="#666666", lw=0.7))
    b.set_xlim(0, 1)
    b.set_ylim(0, 1.02)
    b.set_xticks([0, .25, .5, .75, 1], ["0%", "25%", "50%", "75%", "100%"])
    b.set_yticks([0, .25, .5, .75, 1], ["0%", "25%", "50%", "75%", "100%"])
    b.set_xlabel("Share of the 170 days elapsed")
    b.set_ylabel("Share of deaths already recorded")
    b.set_title("B. How fast the toll accumulated")
    b.grid(axis="x", color="#DDDDDD", lw=0.6)
    b.legend(loc="lower right")
    fig.tight_layout()
    savefig(fig, "fig1_killed_early")


if __name__ == "__main__":
    main()

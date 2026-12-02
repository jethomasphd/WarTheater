#!/usr/bin/env python3
"""
Finding 1 — Killed early.

Question: when, across the 170 days, did the recorded deaths happen?

Outputs
  output/tables/table1_first40_vs_rest.csv
  output/figures/fig1_deaths_and_health_harm.(png|pdf)
  output/numbers/n1_timing.json
"""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from common import (C_INK, C_IRAN, C_LEB, C_OTHER, EARLY_END, LAST_DAY, PHASES,
                    C_HEALTH, TAB_DIR, apply_style, f1, fint, fp, load_daily,
                    load_records, mark_early,
                    mean_difference, pct, savefig, write_numbers)


def day_reaching(cum_share: pd.Series, q: float) -> int:
    """First day on which the cumulative share reaches q."""
    return int(cum_share[cum_share >= q - 1e-12].index[0])


def main() -> None:
    d = load_daily().set_index("day")
    d["other"] = d.us_mil + d.israel_mil
    total = {c: d[c].sum() for c in ("all_deaths", "iran", "iran_civ", "lebanon", "other")}

    # ------------------------------------------------------------- Table 1
    # Two periods only: the first 40 days and the 130 that followed.
    e, l = d.loc[1:EARLY_END], d.loc[EARLY_END + 1:]
    rows = [("Days", EARLY_END, len(l), pct(EARLY_END / LAST_DAY))]
    for lab, col in (("All deaths", "all_deaths"), ("Iran", "iran"), ("Lebanon", "lebanon")):
        rows.append((lab, e[col].sum(), l[col].sum(), pct(e[col].sum() / total[col])))
    t1 = pd.DataFrame([{"Group": r[0], "First 40 days": fint(r[1]),
                        "Remaining 130 days": fint(r[2]),
                        "Share in first 40 days": r[3]} for r in rows])
    t1.to_csv(TAB_DIR / "table1_first40_vs_rest.csv", index=False)
    print("  wrote output/tables/table1_first40_vs_rest.csv")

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
    # One figure for Findings 1 and 2: deaths per day in Iran and Lebanon, with
    # a few dated reports of health-system harm written on the same timeline.
    rec = load_records().set_index("id")
    marks = {
        "Iran": [("IR-H1", "31 hospitals\ndamaged", 0.66), ("IR-H6", "307 health\nfacilities\ndamaged", 0.66),
                 ("WP-3", "Desalination\nplant destroyed:\n~10,000 people\nlose water", 0.66)],
        "Lebanon": [("LB-H5", ">100 health\nworkers killed", 0.55),
                    ("LB-H1", "152 attacks\non health care", 0.80),
                    ("LB-H4", "127 health\nworkers killed", 0.80)],
    }
    apply_style()
    fig, axes = plt.subplots(2, 1, figsize=(7.2, 4.6), sharex=True,
                             gridspec_kw={"hspace": 0.28})
    for ax, (country, col, color) in zip(axes, (("Iran", "iran", C_IRAN),
                                                ("Lebanon", "lebanon", C_LEB))):
        ax.axvspan(0.5, EARLY_END + 0.5, color="#EFEFEF", lw=0, zorder=0)
        ax.bar(d.index, d[col], width=1.0, color=color, lw=0, zorder=2)
        top = 300
        ax.set_ylim(0, top)
        ax.set_yticks([0, 100, 200])
        share = d.loc[1:EARLY_END, col].sum() / total[col]
        ax.set_title(f"{country}: {pct(share, 0)} of recorded deaths in the first 40 days",
                     loc="left")
        for fid, label, yf in marks[country]:
            day = int(rec.loc[fid, "as_of_day"])
            ax.annotate(label, xy=(day, 0), xytext=(day, top * yf),
                        ha="center", va="center", fontsize=6.6, color="#1B5E4B",
                        arrowprops=dict(arrowstyle="-", color=C_HEALTH, lw=0.8,
                                        shrinkA=10, shrinkB=0),
                        bbox=dict(boxstyle="round,pad=0.25", fc="white", ec=C_HEALTH, lw=0.7),
                        zorder=4)
        ax.set_ylabel("Deaths per day")
    axes[0].text(EARLY_END / 2, 285, "First 40 days", ha="center", va="top",
                 fontsize=7, color="#555555")
    axes[1].set_xlim(0.5, LAST_DAY + 0.5)
    axes[1].set_xlabel("Day of the war (Day 1 = 28 February 2026)")
    fig.text(0.01, -0.01, "Boxes: reports of harm to health care or water in the dataset, "
             "placed on the day they describe.", fontsize=6.6, color="#555555")
    savefig(fig, "fig1_deaths_and_health_harm")

if __name__ == "__main__":
    main()

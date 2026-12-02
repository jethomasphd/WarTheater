#!/usr/bin/env python3
"""
Finding 2 — Left damaged.

Question: when was harm to the health system, and to the water, power and
supply lines it depends on, reported — and did it follow the same clock as
the killing?

Evidence: the institution-reported figures in data/institutional_figures.csv
(read from the dataset's 65 humanitarian and infrastructure-damage records).
No index, no interpolation: each figure is shown as reported.

Outputs
  output/tables/tableS1_health_system_record.csv  (supplementary Table S1)
  output/figures/fig2_left_damaged.(png|pdf)
  output/numbers/n2_health.json
"""
import matplotlib.pyplot as plt
import pandas as pd

from common import (C_HEALTH, C_IRAN, C_LEB, C_WATER, EARLY_END, LAST_DAY,
                    TAB_DIR, apply_style, date_of, fint, load_daily, load_records,
                    mark_early, pct, savefig, write_numbers)

# Short, plain wording for each report (Table S1 and Figure 2). Keyed by id.
WHAT = {
    "IR-H1": "31 major hospitals damaged, 12 rendered inactive",
    "IR-H2": "13 attacks on health care verified",
    "IR-H3": "25 hospitals damaged, 9 out of service",
    "IR-H4": "13+ hospitals or health facilities attacked; 6 evacuated",
    "IR-H5": "334 health and emergency centres damaged",
    "IR-H6": "307 health, medical and emergency facilities damaged",
    "IR-H7": "20+ attacks on health care verified, at least 9 deaths",
    "IR-H8": "309 health facilities and 42 ambulances damaged; 7 hospitals evacuated",
    "IR-H10": "Hospital in Ahvaz hit, 12 patients and staff killed (claim; disputed)",
    "WP-6": "Grid disruptions across western Iran; civilian blackouts in several provinces",
    "LB-H8": "3 paramedics among 28 killed in southern Lebanon",
    "IR-H9": "23 attacks on health care verified",
    "WP-5": "Partial power blackouts in Tehran and Karaj",
    "LB-H5": "More than 100 paramedics and health workers killed",
    "LB-H6": "Lebanese Red Cross paramedic killed",
    "LB-H7": "Strike near a hospital in Tyre; UN 'deeply alarmed'",
    "WP-1": "30–40% of the grid offline in western Iran; water treatment disrupted in Ahvaz and Kermanshah",
    "WP-2": "Hospitals running on backup generators",
    "AC-1": "WHO Dubai emergency logistics hub on hold (regional insecurity)",
    "AC-2": "Seized cargo ship said to carry lifesaving medical supplies (unverified)",
    "LB-H1": "152 attacks on health care verified, 103 deaths",
    "LB-H2": "3 hospitals and 41 primary health centres closed; 16 hospitals damaged",
    "LB-H3": "At least 103 health workers killed",
    "LB-H4": "127 health-care workers killed",
    "WP-3": "Bonji (Jask) desalination intake destroyed; ~10,000 people in 20 villages lost drinking water",
    "WP-4": "Two Kuwaiti power-and-desalination plants set ablaze (Kuwait draws ~90% of drinking water from desalination)",
}
# Figures held in cumulative Day-170 inventory records with no stated date.
UNDATED = {"IR-H8", "WP-5", "WP-6"}
DOMAIN = {"IR-H": "Health care, Iran", "LB-H": "Health care, Lebanon",
          "WP-": "Water and power", "AC-": "Medical supply and access"}


def domain_of(fid: str) -> str:
    return next(v for k, v in DOMAIN.items() if fid.startswith(k))


def main() -> None:
    rec = load_records()
    d = load_daily().set_index("day")
    hs = rec[rec.id.isin(WHAT)].copy()
    assert len(hs) == len(WHAT), set(WHAT) - set(hs.id)
    hs["domain"] = hs.id.map(domain_of)
    hs["what"] = hs.id.map(WHAT)
    hs = hs.sort_values(["as_of_day", "id"]).reset_index(drop=True)

    # ------------------------------------------------------------ Table S1
    t2 = pd.DataFrame({
        "Day": hs.as_of_day.astype(int).astype(str),
        "Date": [date_of(x).strftime("%d %b") for x in hs.as_of_day],
        "Area": hs.domain,
        "What was reported": hs.what,
        "Reported by": hs.source,
        "Record": hs.event_id,
    })
    t2.loc[hs.id.isin(UNDATED), "Day"] = "≤170"
    t2.loc[hs.id.isin(UNDATED), "Date"] = "by 16 Aug"
    t2.to_csv(TAB_DIR / "tableS1_health_system_record.csv", index=False)
    print("  wrote output/tables/tableS1_health_system_record.csv")

    # ------------------------------------------------------------- numbers
    v = rec.set_index("id")["value"]
    ir_final, ir_d39 = float(v["IR-H8"]), float(v["IR-H6"])
    leb = d.lebanon
    hw0, hw1 = rec.set_index("id").loc[["LB-H5", "LB-H4"], "as_of_day"]
    after = hs[(hs.as_of_day > EARLY_END) & ~hs.id.isin(UNDATED)]
    n = {
        "n_health_figures": fint(len(hs)),
        "n_after_day40": fint(len(after)),
        "iran_fac_d39": fint(ir_d39),
        "iran_fac_final": fint(ir_final),
        "iran_fac_share_d39": pct(ir_d39 / ir_final),
        "ocha_d35": fint(v["IR-H5"]),
        "hosp_d15": fint(v["IR-H1"]),
        "icrc_d28": fint(v["IR-H3"]),
        "lb_attacks": fint(v["LB-H1"]),
        "lb_hw_0": fint(v["LB-H5"]),
        "lb_hw_un": fint(v["LB-H3"]),
        "lb_hw_1": fint(v["LB-H4"]),
        "lb_hw_span": str(int(hw1 - hw0)),
        "who_iran_d45": fint(v["IR-H9"]),
        "lb_hw_day0": str(int(hw0)),
        "lb_hw_day1": str(int(hw1)),
        "lb_deaths_between": fint(leb.loc[int(hw0) + 1:int(hw1)].sum()),
        "bonji_people": fint(v["WP-3"]),
    }
    write_numbers("n2_health", n)

    # -------------------------------------------------------------- Figure 2
    # One shared day axis; five stacked rows read top to bottom:
    # Iranian deaths / Iran health care / Lebanese deaths / Lebanon health
    # care / water, power and medical supply.
    apply_style()
    fig, axes = plt.subplots(
        5, 1, figsize=(7.2, 6.4), sharex=True,
        gridspec_kw={"height_ratios": [1.1, 1.25, 1.1, 1.0, 1.15], "hspace": 0.12})
    x = d.index.values

    def deaths_row(ax, y, color, label):
        mark_early(ax)
        ax.bar(x, y, width=1.0, color=color, lw=0)
        ax.set_ylabel(label, rotation=0, ha="right", va="center", fontsize=7.2)
        ax.set_ylim(0, max(y.max() * 1.15, 1))
        ax.tick_params(axis="y", labelsize=6.5)

    def events_row(ax, ids, color, label, offsets):
        mark_early(ax)
        ax.set_ylim(0, 1)
        ax.set_yticks([])
        ax.grid(False)
        ax.spines["left"].set_visible(False)
        ax.set_ylabel(label, rotation=0, ha="right", va="center", fontsize=7.2)
        for fid in ids:
            r = hs.loc[hs.id == fid].iloc[0]
            day = int(r.as_of_day)
            ytxt, ha, dx = offsets.get(fid, (0.5, "left", 1.5))
            ax.plot([day], [ytxt], marker="o", ms=4.5, color=color,
                    mec="white", mew=0.6, zorder=3)
            ax.text(day + dx, ytxt, SHORT[fid], fontsize=6.4, va="center", ha=ha,
                    color="#222222")

    SHORT = {
        "IR-H1": "D15  31 hospitals damaged, 12 inactive",
        "IR-H3": "D28  ICRC: 25 hospitals damaged",
        "IR-H5": "D35  OCHA: 334 centres",
        "IR-H6": "D39  IRCS: 307 facilities damaged",
        "IR-H8": "Latest IRCS figure: 309 facilities,\n42 ambulances, 7 hospitals evacuated",
        "LB-H1": "D69  WHO: 152 attacks on health care",
        "LB-H5": "D49  >100 health workers killed",
        "LB-H3": "D73  ≥103 health workers killed (UN)",
        "LB-H4": "D93  127 health workers killed",
        "WP-1": "D11  ICRC: grid 30–40% offline in west;\nhospitals on generators",
        "AC-1": "D45  WHO logistics hub on hold",
        "AC-2": "D55  medical-supply cargo seized (claim)",
        "WP-3": "D140  Bonji desalination intake destroyed\n(~10,000 people) and Kuwaiti\ndesalination plants ablaze",
    }
    deaths_row(axes[0], d.iran, C_IRAN, "Iranian deaths\nper day")
    events_row(axes[1], ["IR-H1", "IR-H3", "IR-H5", "IR-H6", "IR-H8"], C_HEALTH,
               "Health care,\nIran",
               {"IR-H1": (0.83, "left", 1.5), "IR-H3": (0.61, "left", 1.5),
                "IR-H5": (0.39, "left", 1.5), "IR-H6": (0.17, "left", 1.5),
                "IR-H8": (0.55, "right", -2.0)})
    deaths_row(axes[2], d.lebanon, C_LEB, "Lebanese deaths\nper day")
    events_row(axes[3], ["LB-H5", "LB-H1", "LB-H3", "LB-H4"], C_HEALTH, "Health care,\nLebanon",
               {"LB-H5": (0.84, "left", 1.5), "LB-H1": (0.62, "left", 1.5),
                "LB-H3": (0.40, "left", 1.5), "LB-H4": (0.16, "left", 1.5)})
    events_row(axes[4], ["WP-1", "AC-1", "AC-2", "WP-3"], C_WATER,
               "Water, power,\nmedical supply",
               {"WP-1": (0.74, "left", 1.5), "AC-1": (0.38, "left", 1.5),
                "AC-2": (0.14, "left", 1.5), "WP-3": (0.50, "right", -2.0)})
    axes[0].set_title("Health-system harm was reported on the same clock as the killing",
                      loc="left")
    axes[0].text(EARLY_END / 2, axes[0].get_ylim()[1] * 0.93, "Days 1–40",
                 ha="center", va="top", fontsize=6.5, color="#555555")
    axes[-1].set_xlim(0.5, LAST_DAY + 0.5)
    axes[-1].set_xlabel("Day of the war (Day 1 = 28 February 2026)")
    savefig(fig, "fig2_left_damaged")


if __name__ == "__main__":
    main()

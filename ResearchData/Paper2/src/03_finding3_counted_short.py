#!/usr/bin/env python3
"""
Finding 3 — Counted short.

Question: what kind of death does the real-time record capture?

Results (IranWar.ai data only)
  - where Iranian deaths fall: strike days vs other days
  - the 89-day First Ceasefire: deaths recorded vs health-system harm reported

Discussion (the record set beside figures published elsewhere)
  - data/external_figures.csv: later official and published figures, each with
    its URL and access date, entered by hand from the cited source
  - indirect-death scenarios (published ratios x recorded direct deaths)

Outputs
  output/figures/fig2_counted_on_strike_days.(png|pdf)
  output/figures/fig3_official_count_moves.(png|pdf)   (Discussion)
  output/tables/table2_record_vs_published.csv          (Discussion)
  output/numbers/n3_count.json
"""
import matplotlib.pyplot as plt
import pandas as pd

from common import (C_HEALTH, C_INK, C_IRAN, C_OTHER, DATA_DIR, EARLY_END,
                    LAST_DAY, TAB_DIR, apply_style, f1, fint, fp, load_daily,
                    load_records, mark_early, mean_difference, pct, savefig,
                    write_numbers)

# Published indirect-to-direct ratios (Discussion). Sources: docs/METHODS.md.
RATIOS = {"low": 0.5, "average": 4.0}


def main() -> None:
    d = load_daily().set_index("day")
    rec = load_records()
    ext = pd.read_csv(DATA_DIR / "external_figures.csv")
    assert ext.url.str.startswith("http").all(), "every external figure needs a URL"

    # --------------------------------------------- (a) deaths on strike days
    sd = d.strike_day
    md = mean_difference(d.iran, sd)
    on = d.loc[sd == 1, "iran"].sum()
    civ_on = d.loc[sd == 1, "iran_civ"].sum()

    # ------------------------------------------------ (b) the First Ceasefire
    cf = d.loc[41:129]
    harm = rec[~rec.measure.str.startswith("deaths")]
    harm_cf = harm[harm.as_of_day.between(41, 129)]

    # ------------------------------------- Discussion table: record vs published
    v = ext.set_index("id")["value"]
    cum = {"iran": int(d.iran.sum()), "civ": int(d.iran_civ.sum()),
           "leb": int(d.lebanon.sum()), "us": int(d.us_mil.sum())}

    def diff(pub, base):
        return f"{'+' if pub >= base else '−'}{pct(abs(pub - base) / base, 0)}"

    rows = [
        ("Iran, all deaths", fint(cum["iran"]),
         "3,375 to 3,636 (three Iranian and monitoring bodies, April); no final government total",
         f"{diff(v['EX-1'], cum['iran'])} to {diff(v['EX-3'], cum['iran'])}"),
        ("Iranian civilians", fint(cum["civ"]), "At least 1,701 (HRANA, 7 April)",
         f"{f1(v['EX-4'] / cum['civ'])} times"),
        ("Lebanon, all deaths", fint(cum["leb"]), "4,348 (health ministry, 21 August)",
         diff(v["EX-5"], cum["leb"])),
        ("US military", fint(cum["us"]), "14, then 18, 21 and 23 (Pentagon, July–October)",
         f"{diff(v['EX-7'], cum['us'])} to {diff(v['EX-10'], cum['us'])}"),
    ]
    t2 = pd.DataFrame(rows, columns=["Who", "Real-time record", "Published later", "Gap"])
    t2.to_csv(TAB_DIR / "table2_record_vs_published.csv", index=False)
    print("  wrote output/tables/table2_record_vs_published.csv")

    # Within the dataset: the spread of the totals it carried for Iran.
    ir_tot = rec[(rec.country == "Iran") & (rec.measure == "deaths_total")]

    n = {
        "share_strike_days": pct(sd.mean()),
        "iran_on_strike": fint(on),
        "iran_on_strike_share": pct(on / d.iran.sum()),
        "civ_on_strike_share": pct(civ_on / d.iran_civ.sum()),
        "iran_mean_strike": f1(md["mean_1"]),
        "iran_mean_nonstrike": f1(md["mean_0"]),
        "iran_strike_diff": f1(md["diff"]),
        "iran_strike_ci": f"{f1(md['ci_lo'])} to {f1(md['ci_hi'])}",
        "iran_strike_p": fp(md["p"]),
        "cf_days": fint(len(cf)),
        "cf_strike_days": fint(cf.strike_day.sum()),
        "cf_iran": fint(cf.iran.sum()),
        "cf_iran_civ": fint(cf.iran_civ.sum()),
        "cf_harm_reports": fint(len(harm_cf)),
        "cf_harm_lebanon": fint((harm_cf.country == "Lebanon").sum()),
        "cf_harm_other": fint((harm_cf.country != "Lebanon").sum()),
        "civ_share_record": pct(d.iran_civ.sum() / d.iran.sum(), 0),
        "minab_day1_civ": fint(d.loc[1, "iran_civ"]),
        "minab_killed": fint(rec.set_index("id").loc["IR-C7", "value"]),
        "ds_ir_min": fint(ir_tot.value.min()),
        "ds_ir_max": fint(ir_tot.value.max()),
        "ext_hrana_civ": fint(v["EX-4"]),
        "ext_civ_ratio": f1(v["EX-4"] / cum["civ"]),
        "ext_leb_aug": fint(v["EX-5"]),
        "ext_leb_nov": fint(v["EX-6"]),
        "ext_leb_diff": pct((v["EX-5"] - cum["leb"]) / cum["leb"], 0),
        "direct_iran": fint(cum["iran"]),
        "sc_low": fint(RATIOS["low"] * cum["iran"]),
        "sc_avg": fint(RATIOS["average"] * cum["iran"]),
    }
    write_numbers("n3_count", n)

    # -------------------------------------------------------------- Figure 2
    # Two bars: share of days with a recorded strike, share of deaths on them.
    apply_style()
    fig, ax = plt.subplots(figsize=(7.2, 2.0))
    bars = [("Days with a recorded strike on Iran", sd.mean()),
            ("Recorded Iranian deaths that fell on those days", on / d.iran.sum())]
    for y, (lab, val) in zip((1, 0), bars):
        ax.barh(y, 1, color="#E3E3E3", height=0.55)
        ax.barh(y, val, color=C_IRAN, height=0.55)
        ax.text(val - 0.01, y, pct(val, 0), ha="right", va="center", color="white",
                fontsize=11, fontweight="bold")
        ax.text(0, y + 0.42, lab, ha="left", va="center", fontsize=8.5)
    ax.set_xlim(0, 1)
    ax.set_ylim(-0.5, 1.75)
    ax.axis("off")
    savefig(fig, "fig2_counted_on_strike_days")

    # -------------------------------------------------------------- Figure 3
    # Discussion: the Pentagon's public count of US military deaths over time.
    us = ext[ext.group == "US military"].copy()
    us["date"] = pd.to_datetime(us.as_of)
    us = us.sort_values("date")
    fig, ax = plt.subplots(figsize=(7.2, 2.8))
    ax.plot(us.date, us.value, color="#999999", lw=0.9, ls=":", zorder=1)
    ax.scatter(us.date, us.value, s=36, color=C_INK, zorder=3)
    for _, r in us.iterrows():
        ax.text(r.date, r.value + 0.9, f"{int(r.value)}", ha="center", fontsize=8.5,
                fontweight="bold")
    ax.text(pd.Timestamp("2026-07-27"), 12.6, "23 July: falls overnight from 18 to 14;\n"
            "Pentagon cites \"temporary data disruptions\"", fontsize=7, color="#444444",
            va="center")
    ax.text(pd.Timestamp("2026-09-18"), 15.4, "18 September: Washington Post\n"
            "reports an internal count of 22–23", fontsize=7, color="#444444",
            ha="center", va="center")
    ax.set_ylim(10, 26)
    ax.set_yticks([10, 15, 20, 25])
    ax.set_ylabel("US military deaths\n(public count)")
    ax.set_title("The official count moves: US military deaths in the Pentagon's public database",
                 loc="left")
    import matplotlib.dates as mdates
    ax.xaxis.set_major_locator(mdates.MonthLocator())
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%b %Y"))
    ax.set_xlim(pd.Timestamp("2026-07-10"), pd.Timestamp("2026-11-10"))
    savefig(fig, "fig3_official_count_moves")

if __name__ == "__main__":
    main()

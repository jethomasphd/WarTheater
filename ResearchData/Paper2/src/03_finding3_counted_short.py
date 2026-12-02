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
  output/figures/fig3_counted_short.(png|pdf)
  output/tables/table2_record_vs_published.csv   (Discussion table)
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
        ("Iran, all deaths", cum["iran"],
         "3,375 identified victims (Legal Medicine Organization, 12 Apr); 3,468 "
         "(Foundation of Martyrs, 18 Apr); at least 3,636 (HRANA, 7 Apr). No definitive "
         "government total located", f"{diff(v['EX-1'], cum['iran'])} to {diff(v['EX-3'], cum['iran'])}"),
        ("Iranian civilians", cum["civ"],
         "At least 1,701 (HRANA, 7 Apr). Iran's official bodies give no civilian figure",
         f"{f1(v['EX-4'] / cum['civ'])} times"),
        ("Lebanon, all deaths", cum["leb"],
         "4,348 (Ministry of Public Health, 21 Aug); 4,390 (same, 5 Nov)",
         diff(v["EX-5"], cum["leb"]) + " (21 Aug)"),
        ("US military", cum["us"],
         "Pentagon public count: 18 → 14 (23 Jul) → 18 (18 Sep) → 21 (9 Oct) → 23 (29 Oct)",
         f"{diff(v['EX-7'], cum['us'])} to {diff(v['EX-10'], cum['us'])}"),
    ]
    t2 = pd.DataFrame(rows, columns=["Who", "Real-time record",
                                     "Published since (source, date in 2026)", "Difference"])
    t2["Real-time record"] = t2[
        "Real-time record"].map(fint)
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

    # -------------------------------------------------------------- Figure 3
    apply_style()
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 2.9),
                               gridspec_kw={"width_ratios": [1, 2.1]})
    # A. share of days vs share of deaths
    shares = {"Days": sd.mean(), "Iranian deaths\nrecorded": on / d.iran.sum()}
    for i, (lab, s) in enumerate(shares.items()):
        a.bar(i, s, color=C_IRAN, width=0.6)
        a.bar(i, 1 - s, bottom=s, color="#D9D9D9", width=0.6)
        a.text(i, s / 2, pct(s, 0), ha="center", va="center", color="white",
               fontsize=8, fontweight="bold")
    a.set_xticks([0, 1], list(shares))
    a.set_ylim(0, 1)
    a.set_yticks([0, .5, 1], ["0%", "50%", "100%"])
    a.set_title("A. Share on strike days (blue)")
    a.grid(False)
    # B. cumulative Iranian deaths with strike days marked
    mark_early(b)
    b.plot(d.index, d.iran.cumsum(), color=C_IRAN, lw=1.8)
    sdays = d.index[sd == 1]
    b.vlines(sdays, -260, -60, color=C_INK, lw=0.6)
    hd = harm[(harm.country.isin(["Iran", "Region", "Kuwait"])) &
              (harm.as_of_day < 170)].as_of_day
    b.scatter(hd, [3500] * len(hd), marker="v", s=14, color=C_HEALTH, zorder=3)
    b.text(172, 3500, "harm to health,\nwater, supply\nreported",
           fontsize=6.3, va="center", color=C_HEALTH)
    b.text(172, -160, "strike\ndays", fontsize=6.3, va="center", color=C_INK)
    b.text(85, 2350, "89-day ceasefire:\n3 Iranian deaths recorded", fontsize=6.8,
           ha="center", color="#444444")
    b.set_xlim(0.5, LAST_DAY + 0.5)
    b.set_ylim(-300, 3800)
    b.set_xlabel("Day of the war")
    b.set_ylabel("Iranian deaths recorded\n(cumulative)")
    b.set_title("B. The count grows only when strikes are recorded")
    b.yaxis.set_major_formatter(plt.FuncFormatter(lambda y, _: f"{int(y):,}" if y >= 0 else ""))
    fig.tight_layout()
    savefig(fig, "fig3_counted_short")


if __name__ == "__main__":
    main()

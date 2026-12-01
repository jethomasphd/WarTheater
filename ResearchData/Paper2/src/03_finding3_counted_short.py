#!/usr/bin/env python3
"""
Finding 3 — Counted short.

Question: what does the real-time death record capture, and what lies
outside it?

Three plain steps
  (a) Where the record's deaths fall: strike days vs other days.
  (b) The real-time record next to the running and later totals that named
      institutions published (both are rows in the same dataset).
  (c) Indirect deaths are outside the record by construction; we show what
      published indirect-to-direct ratios would imply (a scenario, not an
      estimate).

Outputs
  output/tables/table3_record_vs_institutions.csv
  output/tables/table4_indirect_scenarios.csv
  output/figures/fig3_counted_short.(png|pdf)
  output/numbers/n3_count.json
"""
import matplotlib.pyplot as plt
import pandas as pd

from common import (C_INK, C_IRAN, C_LEB, EARLY_END, LAST_DAY, TAB_DIR,
                    apply_style, date_of, f1, fint, fp, load_daily, load_records,
                    mark_early, mean_difference, pct, savefig, write_numbers)

# Published indirect-to-direct death ratios used as scenarios (Table 4).
# See manuscript, Methods; sources in docs/METHODS.md.
SCENARIOS = [
    (0.5, "0.5 : 1", "Iraq 2003–2011 national household survey: more than 60% of "
                     "excess deaths were violent (Hagopian et al. 2013)"),
    (3.0, "3 : 1", "Low end of the range seen in most conflicts since the 1990s "
                   "(Geneva Declaration Secretariat 2008)"),
    (4.0, "4 : 1", "'Reasonable average' for contemporary conflicts "
                   "(Geneva Declaration Secretariat 2008)"),
    (15.0, "15 : 1", "High end of that range (Geneva Declaration Secretariat 2008)"),
]

MARKERS = {"HRANA": "o", "Hengaw": "s", "Iran Health Ministry": "D",
           "Iran Legal Medicine Organization": "^",
           "Iranian Red Crescent / state media": "v", "Iranian authorities": "P",
           "Lebanese Health Ministry": "o"}


def main() -> None:
    d = load_daily().set_index("day")
    rec = load_records()

    # ------------------------------------------------------------ (a) strike days
    sd = d.strike_day
    md_ir = mean_difference(d.iran, sd)
    iran_on_strike = d.loc[sd == 1, "iran"].sum()
    civ_on_strike = d.loc[sd == 1, "iran_civ"].sum()
    cf = d.loc[41:129]

    # ------------------------------------------- (b) record vs institutions
    cum = {"Iran": d.iran.cumsum(), "Iran civilians": d.iran_civ.cumsum(),
           "Lebanon": d.lebanon.cumsum()}
    sel = rec[rec.measure.isin(["deaths_total", "deaths_civilian"])].copy()
    sel["series"] = [("Iran civilians" if m == "deaths_civilian" else c)
                     for m, c in zip(sel.measure, sel.country)]
    sel["record"] = [int(cum[s].loc[int(a)]) for s, a in zip(sel.series, sel.as_of_day)]
    sel["diff_pct"] = (sel.value - sel.record) / sel.record
    sel = sel.sort_values(["series", "as_of_day", "source"])
    # Table 3 shows every Iranian figure and a spaced selection of the Lebanese
    # ministry's running total (all of them are plotted in Figure 3C).
    lb_show = {"LB-D1", "LB-D12", "LB-D6", "LB-D8", "LB-D11"}
    t3s = sel[(sel.series != "Lebanon") | sel.id.isin(lb_show)]
    order = {"Iran": 0, "Iran civilians": 1, "Lebanon": 2}
    t3s = t3s.sort_values(["series", "as_of_day"], key=lambda s: s.map(order)
                          if s.name == "series" else s)
    t3 = pd.DataFrame({
        "Who": t3s.series,
        "As of": [f"Day {int(a)} ({date_of(a).strftime('%d %b')})" for a in t3s.as_of_day],
        "Reported by": t3s.source,
        "Institution figure": [fint(v) for v in t3s.value],
        "Real-time record": [fint(v) for v in t3s.record],
        "Difference": [f"{'+' if p >= 0 else '−'}{pct(abs(p), 0)}" for p in t3s.diff_pct],
        "Record": t3s.event_id,
    })
    t3.to_csv(TAB_DIR / "table3_record_vs_institutions.csv", index=False)
    print("  wrote output/tables/table3_record_vs_institutions.csv")

    ir = sel[sel.series == "Iran"]
    ic = sel[sel.series == "Iran civilians"]
    lb = sel[sel.series == "Lebanon"]
    lb_last = lb.sort_values("as_of_day").iloc[-1]
    v = rec.set_index("id")["value"]
    minab_day1_civ = int(d.loc[1, "iran_civ"])

    # --------------------------------------------------------- (c) scenarios
    direct = {"Iran": int(d.iran.sum()), "Lebanon": int(d.lebanon.sum())}
    t4 = pd.DataFrame([{
        "Indirect : direct ratio": lab,
        "Where the ratio comes from": src,
        "Iran: indirect deaths implied": fint(r * direct["Iran"]),
        "Iran: total implied": fint((1 + r) * direct["Iran"]),
        "Lebanon: indirect deaths implied": fint(r * direct["Lebanon"]),
        "Lebanon: total implied": fint((1 + r) * direct["Lebanon"]),
    } for r, lab, src in SCENARIOS])
    t4.to_csv(TAB_DIR / "table4_indirect_scenarios.csv", index=False)
    print("  wrote output/tables/table4_indirect_scenarios.csv")

    sc = {r: r * direct["Iran"] for r, _, _ in SCENARIOS}
    n = {
        "share_strike_days": pct(sd.mean()),
        "iran_on_strike": fint(iran_on_strike),
        "iran_on_strike_share": pct(iran_on_strike / d.iran.sum()),
        "civ_on_strike_share": pct(civ_on_strike / d.iran_civ.sum()),
        "iran_off_strike": fint(d.iran.sum() - iran_on_strike),
        "iran_mean_strike": f1(md_ir["mean_1"]),
        "iran_mean_nonstrike": f1(md_ir["mean_0"]),
        "iran_strike_diff": f1(md_ir["diff"]),
        "iran_strike_ci": f"{f1(md_ir['ci_lo'])} to {f1(md_ir['ci_hi'])}",
        "iran_strike_p": fp(md_ir["p"]),
        "cf_days": fint(len(cf)),
        "cf_strike_days": fint(cf.strike_day.sum()),
        "cf_iran": fint(cf.iran.sum()),
        "cf_iran_civ": fint(cf.iran_civ.sum()),
        "ir_min": fint(ir.value.min()),
        "ir_max": fint(ir.value.max()),
        "hengaw_d40": fint(v["IR-D6"]),
        "hrana_d39": fint(v["IR-D5"]),
        "moh_d39": fint(v["IR-D4"]),
        "lmo_d52": fint(v["IR-D7"]),
        "record_d39": fint(cum["Iran"].loc[39]),
        "record_d40": fint(cum["Iran"].loc[40]),
        "record_d52": fint(cum["Iran"].loc[52]),
        "spread_d39_40": f1(v["IR-D6"] / v["IR-D4"]),
        "hrana_civ_d39": fint(v["IR-C5"]),
        "record_civ_d39": fint(cum["Iran civilians"].loc[39]),
        "civ_ratio_d39": f1(v["IR-C5"] / cum["Iran civilians"].loc[39]),
        "hengaw_civ_d40": fint(v["IR-C6"]),
        "minab_killed": fint(v["IR-C7"]),
        "minab_day1_civ": fint(minab_day1_civ),
        "lb_last_day": str(int(lb_last.as_of_day)),
        "lb_last_value": fint(lb_last.value),
        "lb_last_record": fint(lb_last.record),
        "lb_last_diff": pct(lb_last.diff_pct, 0),
        "lb_d16_value": fint(v["LB-D1"]),
        "n_lb_totals": fint(len(lb)),
        "n_lb_shown": fint(len(lb_show)),
        "n_ir_totals": fint(len(ir)),
        "lb_d16_record": fint(cum["Lebanon"].loc[16]),
        "direct_iran": fint(direct["Iran"]),
        "direct_lebanon": fint(direct["Lebanon"]),
        "sc_iran_05": fint(sc[0.5]),
        "sc_iran_3": fint(sc[3.0]),
        "sc_iran_4": fint(sc[4.0]),
        "sc_iran_15": fint(sc[15.0]),
        "sc_iran_total_4": fint(5 * direct["Iran"]),
    }
    write_numbers("n3_count", n)

    # -------------------------------------------------------------- Figure 3
    apply_style()
    fig, axes = plt.subplots(1, 3, figsize=(7.2, 3.0))
    panels = [("A. Iran, all deaths", "Iran", C_IRAN, ir, 8200),
              ("B. Iran, civilians", "Iran civilians", C_IRAN, ic, 1900),
              ("C. Lebanon, all deaths", "Lebanon", C_LEB, lb, 3800)]
    for ax, (title, key, color, pts, ymax) in zip(axes, panels):
        mark_early(ax)
        ax.plot(d.index, cum[key], color=color, lw=1.8, label="Real-time record")
        for src, g in pts.groupby("source"):
            ax.scatter(g.as_of_day, g.value, s=18, marker=MARKERS.get(src, "o"),
                       facecolor="white", edgecolor=C_INK, lw=1.0, zorder=4,
                       label=src.replace("Iran Legal Medicine Organization",
                                         "Legal Medicine Org.")
                                .replace("Iranian Red Crescent / state media",
                                         "Red Crescent / state media")
                                .replace("Lebanese Health Ministry",
                                         "Lebanese Health Ministry\n(running total)"))
        ax.set_xlim(0.5, LAST_DAY + 0.5)
        ax.set_ylim(0, ymax)
        ax.set_title(title)
        ax.set_xlabel("Day of the war")
        ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda y, _: f"{int(y):,}"))
        ax.legend(loc="lower right", fontsize=5.8, handletextpad=0.3,
                  borderaxespad=0.2, labelspacing=0.3)
    axes[0].set_ylabel("Cumulative deaths")
    fig.tight_layout()
    savefig(fig, "fig3_counted_short")


if __name__ == "__main__":
    main()

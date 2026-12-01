#!/usr/bin/env python3
"""
Step 0 — build the two analysis files from the frozen dataset.

  data/daily.csv                  one row per conflict day (170 rows)
  data/institutional_figures.csv  the institution-reported figures (records.py)

Processing decisions D1-D5 are listed in common.py and explained in
docs/METHODS.md. This script applies them and nothing else.
"""
import hashlib

import pandas as pd

from common import (DATA_DIR, DAYS, GROUPS, date_of, dataset_path, load_events,
                    phase_of, write_numbers, fint)
from records import FIGURES

EXPECTED_MD5 = "9a2ac6b3afb7fbc2203ff248bac824fd"   # frozen v1.2 release


def main() -> None:
    path = dataset_path()
    md5 = hashlib.md5(path.read_bytes()).hexdigest()
    print(f"  dataset: {path.name}  md5 {md5}")
    if md5 != EXPECTED_MD5:
        raise SystemExit("Dataset is not the frozen v1.2 release "
                         f"(md5 {md5} != {EXPECTED_MD5}).")
    ev = load_events()
    conf = ev[ev.day_of_conflict.between(1, 170)]

    # ---------------------------------------------------------------- D2
    cas = conf[conf.event_type == "daily_casualty_report"].copy()
    assert len(cas) == 850, len(cas)            # 5 groups x 170 days
    cas["killed"] = pd.to_numeric(cas.casualties_reported, errors="raise")
    wide = (cas.pivot_table(index="day_of_conflict", columns="actor_target",
                            values="killed", aggfunc="sum")
            .reindex(DAYS))
    assert wide.notna().all().all(), "a day/group cell is missing"
    assert set(wide.columns) == set(GROUPS), wide.columns

    daily = pd.DataFrame({"day": DAYS})
    daily["date"] = [date_of(d).isoformat() for d in DAYS]
    daily["phase"] = [phase_of(d) for d in DAYS]
    for label, col in GROUPS.items():
        daily[col] = wide[label].astype(int).values
    daily["iran"] = daily.iran_civ + daily.iran_mil
    daily["all_deaths"] = daily[list(GROUPS.values())].sum(axis=1)

    # ---------------------------------------------------------------- D3
    sf = conf[(conf.source_file == "strikes-iran.json")
              & (conf.event_domain == "STRIKE")]
    locs = sf.groupby("day_of_conflict")["source_record_id"].nunique()
    daily["strike_locations"] = locs.reindex(DAYS, fill_value=0).astype(int).values
    daily["strike_day"] = (daily.strike_locations > 0).astype(int)

    daily.to_csv(DATA_DIR / "daily.csv", index=False)
    print(f"  wrote data/daily.csv ({len(daily)} days x {daily.shape[1]} columns)")

    # ---------------------------------------------------------------- D5
    text = ev.set_index("event_id")["event_description"].fillna("")
    etype = ev.set_index("event_id")["event_type"]
    allowed = {"humanitarian", "infrastructure_damage"}
    rows = []
    for f in FIGURES:
        eid = f["event_id"]
        assert eid in text.index, f"{f['id']}: {eid} not in dataset"
        assert etype[eid] in allowed, f"{f['id']}: {eid} is {etype[eid]}"
        assert f["quote"] in text[eid], f"{f['id']}: quote not found in {eid}"
        rows.append({**f, "record_day": int(ev.loc[ev.event_id == eid,
                                                   "day_of_conflict"].iloc[0])})
    rec = pd.DataFrame(rows)[["id", "event_id", "record_day", "as_of_day", "country",
                              "measure", "value", "source", "quote"]]
    rec.to_csv(DATA_DIR / "institutional_figures.csv", index=False)
    print(f"  wrote data/institutional_figures.csv ({len(rec)} figures, "
          f"all quotes verified against the dataset)")

    n_read = int(conf.event_type.isin(allowed).sum())
    write_numbers("n0_data", {
        "n_rows": fint(len(ev)),
        "n_casualty_rows": fint(len(cas)),
        "n_records_read": fint(n_read),
        "n_strike_days": fint(daily.strike_day.sum()),
        "n_non_strike_days": fint((1 - daily.strike_day).sum()),
        "n_figures": fint(len(rec)),
        "n_death_totals": fint(rec.measure.isin(["deaths_total", "deaths_civilian"]).sum()),
        "n_health_items": fint((~rec.measure.str.startswith("deaths")).sum()),
    })


if __name__ == "__main__":
    main()

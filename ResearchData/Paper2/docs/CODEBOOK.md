# Codebook

## `data/daily.csv` — one row per conflict day (170 rows)

| Column | Type | Definition |
|---|---|---|
| `day` | int | Day of the war; Day 1 = 28 Feb 2026, Day 170 = 16 Aug 2026 |
| `date` | ISO date | Calendar date of `day` |
| `phase` | text | Major Combat (1–40), First Ceasefire (41–129), Resumption (130–152), Diplomatic Pause (153–170) |
| `iran_civ` | int | Deaths recorded that day: Iran (civilian) |
| `iran_mil` | int | Deaths recorded that day: Iran (military) |
| `lebanon` | int | Deaths recorded that day: Lebanon (all; not split into civilians and combatants) |
| `us_mil` | int | Deaths recorded that day: US (military) |
| `israel_mil` | int | Deaths recorded that day: Israel (military) |
| `iran` | int | `iran_civ + iran_mil` |
| `all_deaths` | int | Sum of the five groups |
| `strike_locations` | int | Distinct US/Israeli strike locations in Iran active that day (`strikes-iran.json`) |
| `strike_day` | 0/1 | 1 if `strike_locations > 0` |

Source rows: `event_type == "daily_casualty_report"` (deaths) and
`source_file == "strikes-iran.json"` with `event_domain == "STRIKE"` (strikes).
The death columns are daily values, not running totals.

## `data/institutional_figures.csv` — 60 items copied from the dataset

33 death totals attributed to named institutions, 26 reports of harm to health care,
water, power or medical supply (the health-system record), and Amnesty International's
verified toll for the Minab school strike (`IR-C7`).

| Column | Definition |
|---|---|
| `id` | Short id. `IR-D` Iran deaths; `IR-C` Iran civilian deaths; `IR-H` Iran health care; `LB-D` Lebanon deaths; `LB-H` Lebanon health care; `WP` water/power; `AC` medical supply and access |
| `event_id` | Dataset record the figure is copied from |
| `record_day` | Day of that record in the dataset |
| `as_of_day` | Day the figure refers to (stated date if given, else `record_day`) |
| `country` | Iran, Lebanon, Kuwait or Region |
| `measure` | `deaths_total`, `deaths_civilian`, `deaths_single_incident`, `facilities_damaged`, `hospitals_damaged`, `hospitals_out_of_service`, `facility_attack`, `attacks_on_health_care`, `health_workers_killed`, `water_power`, `access` |
| `value` | The number reported (blank for events with no count) |
| `source` | Source as the record names it ("Not attributed in the record" if none) |
| `quote` | Verbatim text from the record. The pipeline checks it is present on every run |

## `data/external_figures.csv` — figures published since (Discussion only)

| Column | Definition |
|---|---|
| `id` | `EX-1` … `EX-11` |
| `group` | Who was counted |
| `value` | The figure as published |
| `as_of` | Date the figure refers to |
| `source` | Body that issued the figure |
| `publisher` | Outlet where it was found, with date |
| `url` | Web address |
| `accessed` | Date accessed (2026-12-02) |
| `note` | Caveats stated by the source |

## `output/tables/`

| File | Manuscript |
|---|---|
| `table1_first40_vs_rest.csv` | Table 1 — deaths in the first 40 days vs the remaining 130 |
| `table2_record_vs_published.csv` | Table 2 (Discussion) — real-time record beside figures published since |
| `tableS1_health_system_record.csv` | Supplementary Table S1 — every report of harm to health care, water, power and medical supply (26) |

## `output/figures/`

| File | Manuscript |
|---|---|
| `fig1_deaths_and_health_harm` | Figure 1 — deaths per day in Iran and Lebanon, with reports of health-system harm |
| `fig2_counted_on_strike_days` | Figure 2 — share of strike days vs share of Iranian deaths on them |
| `fig3_official_count_moves` | Figure 3 (Discussion) — the Pentagon's public count of US military deaths over time |

## `output/numbers/*.json`

Every number quoted in the manuscript, stored as the exact string that appears in the
text (for example `"early_share_deaths": "79.6%"`). The manuscript template refers to them
as `{{early_share_deaths}}`.

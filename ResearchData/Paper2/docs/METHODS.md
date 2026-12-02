# Methods — every decision, and why

This file lists everything done to the data, with the reason for each step. If a
step is not written here, the pipeline does not do it.

## Principle: the dataset is the source of truth

The IranWar.ai dataset was compiled in real time. Deaths entered it as they were
released, some on the day and some later. The real-time record can therefore
differ from counts that institutions later revised or completed. That
difference is part of what the dataset documents. The paper:

- analyses the real-time record **as recorded**, with no smoothing, reallocation or
  correction;
- takes institutional totals **from the same dataset** (the humanitarian and
  infrastructure-damage records) and sets them beside the record;
- reports differences between the two and does not resolve them.

## The five processing decisions

### D1. Release: frozen v1.2, Days 1–170

`ResearchData/releases/v1.2/iranwar_event_dataset.csv` (4,612 rows; md5
`9a2ac6b3afb7fbc2203ff248bac824fd`, checked by `00_build_data.py`). Day 1 is 28 February
2026 and Day 170 is 16 August 2026. Paper 1 uses the same release, so the two papers
share phases and days.

### D2. Deaths: the daily death record, as recorded

Rows with `event_type == "daily_casualty_report"`: 850 rows, one for each of five groups
on each of 170 days. Column `casualties_reported` is the number of deaths recorded *on
that day* for that group. It is a daily figure, not a running total. The groups are
Iran (civilian), Iran (military), Lebanon (all), US (military) and Israel (military).

- **Iranian deaths = civilian + military.** The main analyses use the total. The
  civilian/military split in the record differs sharply from every institutional count
  (Discussion, Table 2): for example, Day 1 records 5 Iranian civilian deaths, on the day Amnesty
  International verified 168 deaths at the Minab girls' school. The split is examined,
  not relied on.
- **Lebanon (all)** is not divided into civilians and combatants.
- The dataset rates these rows as of medium confidence, and many values are rounded.
  They are estimates compiled from released reports, not registry counts.

### D3. Strike days: the coded strike file only

A day is a strike day if `strikes-iran.json` (the dataset's coded file of US and Israeli
strike locations in Iran) has at least one location active that day: **68 days**.

*Why not "any row in the STRIKE domain"?* The v3 draft used that rule and found 89
strike days. But the STRIKE domain also contains timeline rows that are not strikes: for
example "US 'locked and loaded' to restart combat" (Day 48), CENTCOM blockade statistics
(Days 81, 85), "US pauses Iran strikes" (Day 147), and Israel's strikes in Lebanon (Day
40). The coded strike file has none of these. No equivalent coded file exists for
Lebanon, so strike days are defined for Iran only.

### D4. Phases: Paper 1

Major Combat (1–40), First Ceasefire (41–129), Resumption (130–152) and Diplomatic Pause
(153–170). Paper 1 derives these boundaries from the political narrative and
corroborates them with structural-break tests. "The first 40 days" means Major Combat.

### D5. Death totals and the health-system record: copied, not constructed

**Source.** Every record with `event_type` in {`humanitarian`, `infrastructure_damage`}
(57 + 8 = **65 records**), read in full. Two kinds of item were copied out verbatim.

**(1) Death totals (33).** Every cumulative death total (all deaths, or civilians) that a
record attributes to a **named institution**: a government body or official, UN agency,
Red Cross/Red Crescent body, or monitoring organisation (HRANA, Hengaw). Rules:

- figures credited only to news outlets or trackers (Al Jazeera, PBS) are not used;
- totals the record does not attribute (EVT-0089 "773+"; EVT-0818 "3,073") and a total
  the record says the compiler reconciled (EVT-0754 "~2,915") are not used;
- a figure restated later with the same source and value is used once, at its first date;
- ranges are entered at their lower value ("3,540–3,546" → 3,540; "2,020–2,196+" → 2,020).

**(2) The health-system record (26).** Every report of harm to health care (damage,
attacks, closures, evacuations, health workers killed), to water or power supplies serving
civilians, or to medical supply, **whoever reported it**. The source is shown as the record
names it ("Not attributed in the record" if none). Not included: reports of strain without
harm ("medical facilities operating beyond capacity", EVT-0089) and strikes on power
plants with no reported loss of supply (Bushehr nuclear plant).

**(3) One illustration.** Amnesty International's verified toll for the Day-1 Minab school
strike (168; EVT-0128), used in Finding 3.

Each of the 60 items stores its event id and a verbatim quote (`src/records.py`).
`00_build_data.py` asserts on every run that each quote is present in that record and
that the record is one of the 65.

**Dating.** Each item is dated to the day it refers to. Where the record gives a date,
that date is used ("by March 17" → Day 18; "April 20 figures" → Day 52). Otherwise the
record's own day is used. Three items come from cumulative inventory records of the
Day-170 release that state no compilation date (EVT-3304, EVT-3306). They are shown as
"≤170" and are not counted as "after Day 40".

**Not reconciled.** Sources count different things: hospitals or all facilities,
attacks or damage, verified or claimed. Some sources are parties to the conflict. All
items are shown as reported, side by side.

*Why only these 65 records?* The rule is simple to state and to check, and these records
carry the dataset's institutional reporting. Its cost is that harms recorded only elsewhere
are left out (for example, the Qeshm desalination plant strike, which exists only in the
strike file). The manuscript lists this as a limitation.

## What the paper does not do, and why

| Not done | Reason |
|---|---|
| A composite "health-system stress index" from keyword searches | The v1–v3 register needed 82 screened rows and 17 hand corrections; reviewers found it opaque. A one-sentence rule and a table of every item are clearer and checkable. |
| Interpolating a damage curve between reported figures | Three to five points per series cannot define a curve. The v3 draft's main model depended entirely on how the curve was drawn (see `REVISION_NOTES.md` and `archive/v3_draft/check_draft_finding2.py`). |
| Using the dashboard's running counters (`snapshot_*`) | They switch sources without notice (e.g. Iran: 9,226 → 3,375 overnight on Day 57) and needed interpolation over unobserved days. Named institutional figures replace them. |
| Modelling the strike–death relationship | Not needed for the three questions; Paper 1 covers strike dynamics. |
| Estimating indirect deaths | These data cannot observe them. The Discussion gives two illustrations only. |

## The one statistical tool

**Difference in mean daily deaths.** We regress daily deaths on a 0/1 indicator (Days 1–40
vs 41–170; strike days vs other days). The coefficient is the difference in means. We
report 95% confidence intervals and p-values from Newey–West (HAC) standard errors with a
7-day window, which allows for correlation between neighbouring days (Newey & West 1987).
Implementation: `common.mean_difference()`.

Everything else is counting, shares and arithmetic.

## Indirect-death ratios (Discussion): sources

| Ratio | Source | What the source says |
|---|---|---|
| 3 : 1 and 15 : 1 | Geneva Declaration Secretariat (2008), *Global Burden of Armed Violence*, ch. 2 | "In the majority of conflicts since the early 1990s for which good data is available, the burden of indirect deaths was between three and 15 times the number of direct deaths." |
| 4 : 1 | same | "A reasonable average estimate would be a ratio of four indirect deaths to one direct death in contemporary conflicts." |
| (context) | same, discussion of Table 2.3 | The low ratio in Iraq 2003–07 "is partly due to the intensity of the violence and the relatively well-developed infrastructure (compared to other conflict zones)"; Kosovo 1998–99 was the one case where indirect deaths did not exceed direct deaths. |
| 0.5 : 1 | Hagopian et al. (2013), *PLoS Med* 10(10):e1001533 | Iraq 2003–2011 national cluster survey: more than 60% of excess deaths were directly attributable to violence. That implies fewer than 0.67 indirect deaths per direct death; 0.5 : 1 is used as a round value in that range. |

The Discussion multiplies the real-time record for Iran (3,166) by 0.5 and by 4.
They show scale. They are not estimates, and the paper does not choose among them.
Because Iran had a well-developed health system and infrastructure, the paper notes
that the lower ratios may be the more plausible for Iran.

## Published figures used in the Discussion (`data/external_figures.csv`)

The Introduction, Methods and Results use IranWar.ai data only. The Discussion sets the
real-time record beside official and published figures that appeared later. These were
located by web search on 2 December 2026 and entered by hand, one row per figure, each
with the publisher, web address and access date:

- Iran: Legal Medicine Organization (3,375 identified victims, 12 Apr), Foundation of Martyrs
  (3,468, 18 Apr) and HRANA (≥3,636, of whom ≥1,701 civilians, 7 Apr), reported by AFP.
- Lebanon: Ministry of Public Health totals since 2 March (4,348 on 21 Aug; 4,390 on 5 Nov).
- US military: the Pentagon's public DCAS count over time (14 on 23 Jul after falling from
  18; 18 on 18 Sep; 21 on 9 Oct; 23 on 29 Oct).
- WHO: 23 verified attacks on health care in Iran after duplicate entries were removed
  (situation report, 2 Apr).

The pipeline renders Table 2 from this file and checks that every row has a web address.
Later releases by these sources may change the figures.

## Checks built into the pipeline

- Dataset checksum (D1).
- 850 casualty rows; no missing day/group cell (D2).
- Every institutional figure: event id exists, record type is in the 65, quote present (D5).
- Manuscript: every `{{number}}` must be computed; no key may be defined twice; every
  table must exist. Unused computed numbers are listed at build time.
- Byte-identical outputs across runs (figures and .docx carry no timestamps).

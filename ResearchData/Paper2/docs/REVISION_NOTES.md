# Revision notes

## Revision 4 (December 2026): authorship, final clarity pass, SSRN format

| Change | Detail |
|---|---|
| Authors | Eugene Osei Mensah (first), Prakhar Sharma (second), Aigerim Alpysbekova, Jacob E. Thomas (senior and corresponding), all as the IranWar.ai Working Group. Nigel Masara is not an author; the acknowledgement thanks all dataset contributors without names |
| Why health facilities | New Introduction paragraph, "Why this paper looks at health facilities": hospitals are the link between the direct and indirect tolls, protected under the Geneva Conventions (GC IV, Art. 18) and UN Security Council Resolution 2286. Discussion lesson 2 is now "Protect health care, because it is where the second toll begins" |
| Clarity | Title sharpened ("Deaths, Hospitals and the Limits of Real-Time Counting"); a one-sentence bottom line opens "The finding in brief"; numbered sections; references renumbered in order of first citation |
| SSRN | One-page cover (title, authors, affiliation, working-paper number, date, abstract, keywords, JEL F51/H56/I18/D83, suggested citation); PDF built automatically; `docs/SSRN_FORM.md` generated with paste-ready form fields; use-of-AI statement added |

## Revision 3 (December 2026): a fast read, with a prophetic close

Requested by the senior author: still too complex; some figures did not make sense; make
it a fast, high-impact read; give the information-flood argument its own prophetic section.

| Change | Detail |
|---|---|
| Length | Main text about 2,430 → 1,425 words; abstract 282 → about 200 words; 9 pages including references and supplement |
| Figures | Each figure now shows one idea. **Fig 1:** deaths per day in Iran and Lebanon, with six labelled health-system reports on the same timeline (Findings 1 and 2 together). **Fig 2:** two bars: 40% of days had a recorded strike; 98% of Iran's recorded deaths fell on them. **Fig 3 (Discussion):** the Pentagon's public count of US military deaths, 18 → 14 → 18 → 21 → 23. Removed: cumulative-share curves and the five-row timeline |
| Tables | Table 1 cut to the first 40 days vs the remaining 130 (4 rows). Table 2 (Discussion) cut to four short rows |
| Prophetic section | New Discussion section, "The information flood: what comes next". It cites the first IranWar.ai paper's two-layer flood and its "political facts" stance, then makes four forecasts: machines write the first count; history is revised quietly; machines learn from machines; the uncounted disappear. It closes with the defence: a record that remembers |
| Accuracy vs advantage | The WHO duplicate-entry fix (a correction) is set against the Pentagon's overnight drop and later rise, with the point that numbers alone cannot show intent but a frozen record can show the change |

## Revision 2 (December 2026): simpler, shorter, clearer about why it matters

Requested by the senior author: simpler and shorter, clearer about why the work matters,
readable by a lay reader. IranWar.ai data only in the Introduction, Methods and Results;
comparison with official figures, and the meta-argument about the information flood, in
the Discussion.

| Change | Detail |
|---|---|
| Length | Main text 3,457 → about 2,430 words; abstract 340 → 282 words; 4 tables → 2 (+1 supplementary) |
| Why it matters | New three-bullet "Why this matters" panel after the abstract |
| Data-only Results | The Results now use only the IranWar.ai record. The record-vs-institution comparison (old Table 3, old Figure 3) and the indirect-death scenarios (old Table 4) were removed from the Results |
| New Figure 3 | Share of strike days vs share of deaths, plus the cumulative Iranian count flat through the ceasefire |
| Health-system list | Old Table 2 is now Supplementary Table S1 |
| Discussion | New Table 2 sets the real-time record beside figures published since (Iran, Iranian civilians, Lebanon, US military), each sourced online (`data/external_figures.csv`). New sections: revisions for accuracy (WHO duplicate fix, Lebanon running total) vs revisions that are harder to read (Pentagon count 18 → 14 → 21 → 23; Iran's competing state totals); daily AI-compiled open-source records and the information flood, citing the original IranWar.ai paper; indirect deaths as illustrations |
| Language | Plain words throughout; statistical terms explained where used |

---

## Revision 1 — from the v3 draft to the first submission version

**Feedback received on the v3 draft (`archive/v3_draft/paper2_v3_eugene_edit.docx`):**
too dense and confusing; data cleaning and processing decisions unclear; simplify to three
findings that work together.

This file records what changed and why, so co-authors and reviewers can follow each step.

## 1. Structure

| v3 draft | Submission version |
|---|---|
| ~10,300 words; 11 tables; 5 figures; drafting notes, glossary and box | ~3,500-word main text in IMRAD form; 4 tables; 3 figures; one figure and one table per finding (Finding 3 has two tables) |
| Three statistical toolkits (ANOVA/Holm/Hedges' g, Fisher-z correlations, interaction regression with Johnson–Neyman) | One tool: a difference in mean daily deaths with autocorrelation-robust CIs. Everything else is counting and arithmetic |
| Data choices spread across sections, a box and drafting notes | Five processing decisions, listed in one place (Methods; `docs/METHODS.md`) |

## 2. The three findings

| | v3 draft | Submission | Status |
|---|---|---|---|
| 1 | The war killed early | **Killed early** | Kept; same numbers (79.6%, 98.7%, Day 21) |
| 2 | "As facility damage accumulated, each additional strike was associated with more civilian deaths" | **Left damaged**: health-system harm was reported on the same clock as the killing | **Replaced** (see §3) |
| 3 | The counted dead are a floor | **Counted short** | Kept and rebuilt on institutional figures (see §4) |

The argument is still "killed early, left fragile, counted short", now with evidence that
holds: the killing and the damage happened in the same weeks, and the count cannot
see what follows.

## 3. Why the draft's Finding 2 was replaced

The draft's damage measure was a straight-line curve drawn through three reported figures
(31 on Day 15, 307 on Day 39, 309 on Day 170). Such a curve is a fixed function of the
calendar: it rises over Days 1–39 and is flat afterwards. Swapping it for plain measures
of time removes the result (`archive/v3_draft/check_draft_finding2.py`, reproducible):

| Model (outcome: Iranian civilian deaths per day) | Interaction | HAC p |
|---|---|---|
| Draft: strikes × interpolated damage curve | +0.0145 | .006 |
| Strikes × (Day ≥ 40) | +0.106 | .748 |
| Strikes × day | −0.0041 | .355 |
| Within Days 1–39 alone, where the curve moves: r = +0.09, slope +0.18 | | .57 |

The draft's own phase check (strikes × Resumption, p = .894) and its within-period slopes
(+0.44 in Days 16–39, falling to +0.29 after Day 40) pointed the same way. The
interaction came from the shape of the drawn curve, not from the data. A reviewer would
find this, so the finding could not be kept. The draft's outcome, Iranian *civilian*
deaths, also turned out to be unreliable (§4c).

The new Finding 2 uses the institutional figures directly, with no curve and no model.
It shows that health-system harm followed the same clock as the killing in each
country: front-loaded in Iran, continuing in Lebanon, and extending to water and supply
lines afterwards.

## 4. Data corrections

a. **Strike days.** The draft counted 89 "strike days" from any STRIKE-domain row. Those
   rows include items that are not strikes ("US 'locked and loaded'", blockade statistics,
   "US pauses Iran strikes", and Israeli strikes in Lebanon). Now defined from the coded
   strike file only: 68 days.

b. **Attribution of the 307 figure.** The draft (and v1/v2 code) labelled "307 health
   facilities damaged" as WHO. The dataset record (EVT-0390) attributes it to the Iranian
   Red Crescent; WHO's figure in the same record is "20+ attacks on healthcare … at least 9
   deaths". Corrected.

c. **Iranian civilian deaths.** The real-time record's civilian category (543 over 170
   days) is lower than every institutional civilian count: 522 by Day 39 against HRANA's
   1,701 and Hengaw's 1,030. On Day 1 it lists 5 civilians, the day Amnesty verified 168
   deaths at the Minab school. Main analyses now use total Iranian deaths. The civilian
   gap is itself reported as a result (Finding 3).

d. **Dashboard counters removed.** The draft's "upper bound" came from the dashboard's
   running counters. These switch sources without notice (Iran: 9,100 on Day 40 tracking
   Hengaw, re-anchored to 3,375 on Day 57) and were interpolated across unobserved days.
   Replaced by 33 death totals from named institutions, each with its event id and
   verbatim quote.

e. **Keyword register removed.** The 21-event "Health-System Stress Index" (82 screened
   rows, 17 hand corrections) was the decision reviewers found least clear. Replaced by
   a one-sentence selection rule (every report of harm to health care, water, power or
   medical supply in the 65 humanitarian and infrastructure-damage records) and a table
   that prints every item used (Table 2, 26 reports).

f. **Dates.** "April 20 figures" is Day 52, not Day 53. Every dated figure was rechecked
   against the calendar.

## 5. The scenarios (Table 4 in Revision 1; Discussion text in Revision 2)

- The draft's "1:1 very conservative floor" has no basis in the literature, and ratios
  below 1 occur (Iraq national survey; Kosovo). It was replaced by 0.5:1, from Hagopian
  et al. (2013): more than 60% of excess deaths in Iraq 2003–2011 were violent.
- The 3:1–15:1 range and the 4:1 average were checked against the Geneva Declaration
  report's own wording (quoted in `docs/METHODS.md`). That report attributes low ratios
  to intense violence and well-developed infrastructure, which describes Iran, so the
  Discussion says the lower scenarios may be the more plausible for Iran.
- Scenarios now use one base, the real-time record (3,166 Iran; 2,993 Lebanon), instead
  of a two-bound range.

## 6. On the dataset as the source of truth

Following the senior author's instruction, the paper treats the real-time record as the
object of study. Deaths entered as they were released, some on the day and some later.
Differences from later official totals are reported as findings about how this war was
counted. They are not treated as errors to correct.

## 7. Clinical voice

Eugene's ward and water-chain passages were the most vivid writing in the draft. In a
research article they are compressed into the Discussion ("A mass-casualty surge is met
with the staff, blood, beds and power available at that moment…"; the dialysis, delivery
and diarrhoeal-illness examples in Finding 3). The full passages suit a companion
commentary or op-ed, and the press brief is written to support one.

## 8. Completeness audit of the source records

A final pass re-read all 65 humanitarian and infrastructure-damage records against the
selection rule. It added items an earlier pass had missed, including the Lebanese health
ministry's "100+ paramedics/health workers dead" on Day 49. That figure gives the
Lebanese health-worker trend a single source (more than 100 on Day 49, 127 on Day 93).
Exclusions that needed judgement are listed by event id in `docs/METHODS.md` (D5).

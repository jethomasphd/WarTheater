---
title: "Killed early, left damaged, counted short: what a real-time record of the 2026 US–Iran war shows, and what it cannot"
---

**Eugene Osei Mensah, BSN, RN**^1^ and **Jacob E. Thomas, MA, PhD**^1^

^1^ [Affiliation to be completed at submission]

Corresponding author: Jacob E. Thomas [contact to be completed at submission]

Original research · Main text {{WORDCOUNT}} words · 2 tables · 3 figures · Data and code: github.com/jethomasphd/WarTheater, `ResearchData/Paper2/`

# Abstract

**Background.** The first death tolls the world sees from a war are now compiled within hours from open sources, increasingly by artificial intelligence (AI). We asked what one such real-time record of the 2026 US–Iran war shows, and what it cannot show.

**Methods.** We analysed the first 170 days (28 February–16 August 2026) of the IranWar.ai dataset, a daily open-source record built by AI agents under human review. We used its daily deaths, its reports of harm to health care and water, and its record of strike days.

**Results.** Of {{total_deaths}} recorded deaths, {{early_share_deaths}} occurred in the first 40 days, including {{iran_early_share}} of Iran's. Iran's health system was hit in the same weeks: {{iran_fac_d39}} of {{iran_fac_final}} damaged health facilities had been reported by Day 39. Of Iran's recorded deaths, {{iran_on_strike_share}} fell on days with a recorded strike; across an {{cf_days}}-day ceasefire the record holds {{cf_iran}}.

**Conclusions.** Most of the killing came early, while hospitals were being damaged. The record counts people killed on the day of a strike, so it cannot see those who die later from the damage. Official counts published since then differ from it and have been revised up and down. Every toll from this war is a floor.

# Key points

- **Four in five recorded deaths came in the first 40 days.** For Iran, 99%. The window to protect civilians was weeks, not months.
- **Hospitals were hit while the dying peaked.** Damage of this kind keeps killing after the bombing stops, and those deaths are not counted.
- **War counts are floors, and they move.** As AI writes the first draft of war, a count that is frozen, sourced and dated is the only defence against quiet rewriting.

# Introduction

Every war has two death tolls. One is the people killed by the bombs. The other is the people who die later, because the hospital, the water plant or the power line they depended on was destroyed. The first toll is counted. The second almost never is.

The first numbers the public sees about a war are now assembled within hours from news reports, official statements and humanitarian agencies, and more and more often by AI systems. The IranWar.ai dataset is one such record. It has followed the 2026 US–Iran war every day since the first strikes on 28 February 2026. AI agents draft each day's update from named sources, a person reviews it, and every entry keeps its source [1].

We asked three questions of the record's first 170 days. When did people die? When was the health system hit? And what kind of death can a real-time record count?

# Methods

We used the frozen release (v1.2) of the IranWar.ai dataset, covering Days 1–170 (28 February–16 August 2026) [1]. We took three things from it, exactly as recorded:

- **Daily deaths:** the number of deaths recorded each day for Iran (civilian and military combined), Lebanon, and the US and Israeli militaries. We call this the **real-time record**.
- **Health-system harm:** every report of damage to health care, water, power or medical supply in the dataset's {{n_records_read}} humanitarian and infrastructure records ({{n_health_items}} reports; Supplementary Table S1).
- **Strike days:** days on which the dataset's coded list of US and Israeli strikes on Iran shows at least one strike ({{n_strike_days}} of 170 days).

We report counts and percentages. For one comparison, deaths per day in the first 40 days against the rest, we give a 95% confidence interval: the range in which the true difference plausibly lies. The interval uses a standard adjustment for the fact that a deadly day tends to follow a deadly day [2]. One command rebuilds every number, table and figure from the frozen data. The study uses only public, aggregate records.

# Results

## Killed early

The record holds {{total_deaths}} deaths. {{early_share_deaths}} of them came in the first 40 days, which were {{early_share_days}} of the period (Table 1; Figure 1). Deaths averaged {{all_mean_early}} a day in the first 40 days and {{all_mean_later}} a day afterwards, a difference of {{all_diff}} (95% confidence interval {{all_ci}}). For Iran, {{iran_early_share}} of recorded deaths came in the first 40 days. Lebanon was different: the fighting there went on, and {{lebanon_after}} more Lebanese deaths were recorded after Day 40.

**Table 1. Deaths in the real-time record: the first 40 days against the rest.**

{{TABLE:table1_first40_vs_rest}}

## Left damaged

The health system was hit on the same clock (Figure 1). In Iran, {{hosp_d15}} hospitals had been reported damaged by Day 15, and {{iran_fac_d39}} health facilities by Day 39. The latest figure in the dataset is {{iran_fac_final}}, so {{iran_fac_share_d39}} of the damage had been reported within the first 40 days. In Lebanon, where the killing went on, so did the killing of health workers: more than {{lb_hw_0}} by Day {{lb_hw_day0}}, and {{lb_hw_1}} by Day {{lb_hw_day1}}. Harm to water outlasted the main fighting. On Day 140 a desalination plant in southern Iran was destroyed, leaving about {{bonji_people}} people without drinking water.

![**Figure 1. When people died, and when the health system was hit.** Deaths recorded each day in Iran and Lebanon. The first 40 days are shaded. Boxes mark reports of harm to health care or water on the day they describe.](../output/figures/fig1_deaths_and_health_harm.png){width=100%}

## Counted short

Only {{share_strike_days}} of days had a recorded strike on Iran, yet those days hold {{iran_on_strike_share}} of Iran's recorded deaths (Figure 2). When the strikes paused, the count stopped: across the {{cf_days}}-day ceasefire the record holds {{cf_iran}} Iranian deaths. The record counts people killed by a strike, on the day of the strike. A patient who dies after missing dialysis, a mother who dies in a birth without a skilled attendant, a child who dies from unsafe water: none of them can appear in it.

![**Figure 2. The count only moves when bombs fall.** Share of the 170 days with a recorded strike on Iran, and share of Iran's recorded deaths that fell on those days.](../output/figures/fig2_counted_on_strike_days.png){width=100%}

# Discussion

## What this means

Most of the killing in this war came in its first six weeks, and Iran's hospitals were being damaged in those same weeks. Protection that arrives late arrives too late: ceasefires, limits on strikes near hospitals and emergency medical supplies matter most at the start. The damage itself keeps killing after the bombs stop, and the record cannot see those deaths. Studies of earlier wars suggest how many there could be. Estimates range from fewer than one indirect death for each direct death, as in Iraq after 2003, to an often-quoted average of four [3–5]. For Iran that would mean between {{sc_low}} and {{sc_avg}} deaths that no count yet includes. Only a household survey after the war can say [6].

## The count keeps moving

Official figures published since the record closed tell a second story (Table 2). Nine months after the war began, we could find no final death toll from Iran's government. Two of its own agencies gave different totals within a week of each other [P1]. A monitoring group counted {{ext_civ_ratio}} times as many Iranian civilians as the real-time record [P1], and the record itself contains the reason. It notes that a single strike on a girls' school on Day 1 killed {{minab_killed}} people, yet lists {{minab_day1_civ}} Iranian civilian deaths for that day. Lebanon's health ministry, which keeps adding deaths as bodies are recovered, reported {{ext_leb_diff}} more deaths than the record [P2].

**Table 2. The real-time record beside figures published later.**

{{TABLE:table2_record_vs_published}}

*Note. Published figures were found online and checked on 2 December 2026 (sources P1–P8 in the References).*

Official counts also move. In April, the World Health Organization removed attacks on Iranian health care that a software glitch had entered twice [P4]. That revision was a correction. In July, the Pentagon's public count of US military deaths fell overnight from 18 to 14, and the department blamed "temporary data disruptions" (Figure 3) [P5]. In September, the Washington Post reported that internal figures were higher [P6]. The Defense Secretary called the report "a complete lie" [P7], and within weeks the public count rose to 21 and then 23 [P7, P8]. Some revisions correct the record. Others may manage it. The numbers alone cannot tell us which. A frozen, dated record can at least show that a number changed, when, and in which direction.

![**Figure 3. The official count moves.** US military deaths in the Pentagon's public casualty database, as published on each date. Dots are published values; dotted lines only join them. Sources P5–P8.](../output/figures/fig3_official_count_moves.png){width=100%}

## The information flood: what comes next

The first IranWar.ai paper warned of an information flood with two layers [1]. The first layer is that information now arrives faster than anyone can check it. The second is that powerful actors exploit that speed on purpose. That paper urged readers to treat disagreements between sources "as political facts before reading them as errors." The death counts of this war show both layers at work. We see four things coming.

**1. The first count will be written by machines.** In the next war, AI agents will compile death tolls from open sources within hours of the first strike, as they did here. Most readers will not know a machine wrote what they are reading. That first number will become the anchor every later figure is measured against.

**2. History will be revised quietly.** Official counts will arrive later, and they will move. Some revisions will correct honest errors; some will serve someone's interest. Once attention has moved on, a changed number simply replaces the old one, and the change leaves no trace unless someone kept the original.

**3. Machines will learn from machines.** AI summaries of daily records will become the training data for the next AI systems. Each step strips away the source and the doubt, until a rough estimate from the first week of a war is repeated years later as fact [1, 7].

**4. The uncounted will disappear.** Records built from strikes will count the people killed by strikes. Those who die later from broken hospitals and poisoned water will vanish from memory unless someone holds the record open.

The defence is not a better number. It is a record that remembers: frozen at regular intervals, dated, linked to its sources, and kept beside the counts that disagree with it. Anyone, person or machine, should be able to ask where a number came from and how it changed. In the wars to come, the hardest question will not be how many died. It will be who counted, when, and whether anyone kept the first count.

## Limitations

The real-time record is built from released reports, not a register of deaths. Its daily figures are estimates, and its labels of who was a civilian should not be relied on. The health-system reports are reports, not a census, and some come from parties to the war. The published figures in Table 2 may change after our check.

# Conclusion

In the first 170 days of the 2026 US–Iran war, most of the killing came in six weeks, while Iran's hospitals were being damaged. The real-time record counts people killed on the day of a strike, so it cannot see the people the damage kills later. The official counts that followed have moved up and down. Every toll from this war is a floor. Every count should carry its source and its date, and the first count should be kept.

# Declarations

**Ethics.** Not applicable: public, aggregate records only; no individual-level data.

**Data and materials.** The dataset (release v1.2), code and all derived files are at github.com/jethomasphd/WarTheater (`ResearchData/releases/v1.2/`, `ResearchData/Paper2/`). Published figures are listed with web addresses in `ResearchData/Paper2/data/external_figures.csv`.

**Competing interests.** [To be confirmed by the authors at submission.]

**Funding.** [To be confirmed by the authors at submission.]

**Authors' contributions.** EOM conceived the three-finding framing, drafted the clinical interpretation and wrote the first draft. JET designed the analysis, built the dataset and pipeline, and revised the manuscript. Both authors approved the final version. [Authors to confirm.]

**Acknowledgements.** We thank the IranWar.ai dataset contributors, A. Alpysbekova, N. Masara and P. Sharma.

# References

1. Thomas JE, Alpysbekova A, Osei Mensah E, Masara N, Sharma P. IranWar.ai: an open-source event-level dataset of the 2026 US–Iran conflict. Preprint; 13 May 2026. github.com/jethomasphd/WarTheater.
2. Newey WK, West KD. A simple, positive semi-definite, heteroskedasticity and autocorrelation consistent covariance matrix. Econometrica. 1987;55(3):703–708.
3. Geneva Declaration Secretariat. Global Burden of Armed Violence. Geneva: Geneva Declaration Secretariat; 2008. Chapter 2.
4. Hagopian A, Flaxman AD, Takaro TK, Esa Al Shatari SA, Rajaratnam J, Becker S, et al. Mortality in Iraq associated with the 2003–2011 war and occupation: findings from a national cluster sample survey by the University Collaborative Iraq Mortality Study. PLoS Med. 2013;10(10):e1001533.
5. Khatib R, McKee M, Yusuf S. Counting the dead in Gaza: difficult but essential. Lancet. 2024;404(10449):237–238.
6. Checchi F, Roberts L. Documenting mortality in crises: what keeps us from doing better? PLoS Med. 2008;5(7):e146.
7. Shumailov I, Shumaylov Z, Zhao Y, Papernot N, Anderson R, Gal Y. AI models collapse when trained on recursively generated data. Nature. 2024;631(8022):755–759.

**Published sources** (checked 2 December 2026)

- P1. Agence France-Presse. Iran reports 3,468 dead in war with US, Israel: official. Arab News, 18 April 2026. arabnews.com/node/2640414/middle-east
- P2. Israeli strikes push up Lebanon's death toll, deepen economic strain. CGTN, 22 August 2026. news.cgtn.com
- P3. Lebanon says death toll from Israeli aggression rises to 8,957. SANA, 6 November 2026. sana.sy/en/middle-east/2356453
- P4. World Health Organization, Regional Office for the Eastern Mediterranean. Middle East situation report 4, 2 April 2026. emro.who.int
- P5. Pentagon lowers count of Iran war dead and wounded, sparking questions. ABC News / Good Morning America, 25 July 2026. goodmorningamerica.com
- P6. Robertson N, Copp T, Strobel WP, Horton A. More U.S. troops have died amid Iran war than Pentagon has disclosed publicly. The Washington Post, 18 September 2026.
- P7. Copp T, Robertson N, Horton A, Strobel WP. Pentagon raises official toll of troops who died during war with Iran to 21. The Washington Post, 10 October 2026.
- P8. Pentagon Iran war troop deaths. Stars and Stripes, 29 October 2026. stripes.com

# Supplementary Table S1

**Table S1. Every report of harm to health care, water, power and medical supply in the dataset's humanitarian and infrastructure records.**

{{TABLE:tableS1_health_system_record}}

*Note. Record: the dataset entry each row is copied from; the analysis checks the quoted text on every run. Reports are shown as recorded, with the source the entry names. Some are unverified claims. Items dated ≤170 come from end-of-period inventories that do not state when they were compiled.*

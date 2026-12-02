---
title: "Killed early, left damaged, counted short: what a real-time record of the 2026 US–Iran war shows about deaths and health-system harm"
---

**Eugene Osei Mensah, BSN, RN**^1^ and **Jacob E. Thomas, MA, PhD**^1^

^1^ [Affiliation to be completed at submission]

Corresponding author: Jacob E. Thomas [contact to be completed at submission]

Article type: Original research · Main text: {{WORDCOUNT}} words · 2 tables, 3 figures, 1 supplementary table

Data and code: IranWar.ai Event-Level Research Dataset, release v1.2 (Days 1–170; 28 February–16 August 2026). github.com/jethomasphd/WarTheater, `ResearchData/Paper2/`.

# Abstract

**Background.** The first numbers the world sees about a war are now compiled in real time from open sources, increasingly with the help of artificial intelligence (AI). We used one such record to ask when people died in the 2026 US–Iran war, when the health system was harmed, and what kind of death a real-time record can count.

**Methods.** We analysed the frozen IranWar.ai Event-Level Research Dataset (v1.2), a daily open-source record of the war's first 170 days (28 February–16 August 2026). We used its daily death counts for five groups, its reports of harm to health care, water, power and medical supply, and its coded record of strike days. We compared periods by their average daily deaths, with confidence intervals that allow for day-to-day correlation.

**Results.** Of {{total_deaths}} recorded deaths, {{early_share_deaths}} fell in the first 40 days ({{early_share_days}} of the period), including {{iran_early_share}} of Iranian deaths. Harm to Iran's health system was reported in the same weeks: {{iran_fac_d39}} of {{iran_fac_final}} damaged health facilities by Day 39. In Lebanon, where fighting continued, so did the killing of health workers (from more than {{lb_hw_0}} to {{lb_hw_1}} between Days {{lb_hw_day0}} and {{lb_hw_day1}}). Of recorded Iranian deaths, {{iran_on_strike_share}} fell on the {{share_strike_days}} of days with a recorded strike. Across an {{cf_days}}-day ceasefire the record holds {{cf_iran}}.

**Conclusions.** Most recorded killing happened in six weeks, while the health system was also being damaged. Because the record counts deaths on strike days, it cannot see the deaths that follow from that damage. Official figures published since then differ from the real-time record and have themselves been revised up and down. Every toll from this war is a floor, and every count should carry its source and date.

**Keywords:** armed conflict; mortality; attacks on health care; open-source intelligence; real-time data; artificial intelligence; Iran; Lebanon.

# Why this matters

- **The window to protect people was weeks, not months.** Four in five recorded deaths happened in the first 40 days. For Iran, nearly all of them did.
- **The health system was hit at the same time.** Hospitals were being damaged during the weeks they were needed most. Damage of this kind goes on killing people after the bombing stops, through untreated illness, unsafe water and lost power.
- **The numbers are floors, and they move.** A real-time record counts the people killed on the day of a strike. Official counts released later differ from it, and some have been quietly revised. As AI systems increasingly write the first draft of these records, how a number was made matters as much as the number.

# Introduction

Wars kill in two ways. Some people die directly, killed by a strike. Others die later, because the hospital that would have treated them, the water plant that supplied them or the power that ran their dialysis machine has been destroyed. The first kind of death is usually counted. The second rarely is.

The first numbers the public sees about a war are now assembled within hours from open sources: official statements, news reports, humanitarian agencies and monitoring groups. Increasingly, AI systems do the assembling. These real-time records shape what journalists report, what governments say and, eventually, what future AI systems learn. Yet we seldom ask what such a record is able to see.

The IranWar.ai Event-Level Research Dataset is one such record [1]. It has tracked the 2026 US–Iran war every day since the first strikes on 28 February 2026. AI research agents draft each day's update from curated sources, a human operator reviews it, and every record keeps its source and a confidence rating. Its frozen release v1.2 covers the war's first 170 days.

We used this record, and only this record, to answer three questions:

1. **When did the recorded deaths occur?**
2. **When was harm to the health system reported?**
3. **What kind of death does a real-time record count?**

# Methods

## Data

We used the frozen v1.2 release of the IranWar.ai dataset: {{n_rows}} records covering Days 1–170 (28 February–16 August 2026), where Day 1 is the first day of the war [1]. The analysis checks the file's digital fingerprint (checksum) before it runs, so the results always come from the same frozen data. We took three things from the dataset and used them exactly as recorded.

- **Daily deaths.** For each day and each of five groups (Iranian civilians, Iranian military, Lebanon, US military, Israeli military), the dataset records the number of deaths reported that day ({{n_casualty_rows}} records in all). We call this the **real-time record**. Iranian deaths are the civilian and military counts added together. Lebanese deaths are not divided into civilians and combatants.
- **Reports of harm to the health system.** We read all {{n_records_read}} records that the dataset classes as humanitarian or infrastructure-damage events. From them we copied every report of harm to health care (damage, attacks, closures, evacuations, health workers killed), to water or power supplies serving civilians, or to medical supply. There were {{n_health_items}} such reports. Each was copied word for word with its record number, and each is dated to the day it describes.
- **Strike days.** A strike day is a day on which the dataset's coded list of US and Israeli strike locations in Iran shows at least one active strike ({{n_strike_days}} of 170 days). No equivalent list exists for Lebanon.

We divided the war into the four phases used in Paper 1 of this series [2]: Major Combat (Days 1–40), First Ceasefire (Days 41–129), Resumption (Days 130–152) and Diplomatic Pause (Days 153–170).

## Analysis

Most results are counts and percentages. To compare two sets of days, such as the first 40 days against the rest, we report the difference in average deaths per day with a 95% confidence interval. A confidence interval is the range within which the true difference plausibly lies. Because a deadly day tends to be followed by another, we used a standard method (Newey–West, with a seven-day window) that widens the interval to allow for that. We did not model, adjust or correct the data.

## Reproducibility and ethics

One command (`bash run_all.sh`) rebuilds every number, table and figure, and this manuscript, from the frozen dataset. Every number in the text is inserted automatically from the analysis. The study uses public, aggregate records and no information about individuals, so ethical review was not required.

# Results

## 1. Killed early

The real-time record holds {{total_deaths}} deaths over 170 days: {{iran_total}} Iranian, {{lebanon_total}} Lebanese, {{us_mil_total}} US military and {{israel_mil_total}} Israeli military (Table 1).

The first 40 days were {{early_share_days}} of the period but held {{early_share_deaths}} of the deaths ({{early_deaths}} of {{total_deaths}}; Figure 1). Half of all deaths had been recorded by Day {{day_half_all}}. Deaths averaged {{all_mean_early}} per day in the first 40 days and {{all_mean_later}} per day afterwards, a difference of {{all_diff}} deaths per day (95% confidence interval {{all_ci}}).

For Iran the concentration was nearly complete: {{iran_early}} of {{iran_total}} Iranian deaths ({{iran_early_share}}) were recorded by Day 40, and {{iran_ceasefire}} in the {{cf_days}}-day ceasefire that followed. Lebanon was different. The fighting there did not stop, and {{lebanon_after}} Lebanese deaths were recorded after Day 40, about {{lebanon_ceasefire_per_day}} a day through the ceasefire.

**Table 1. Deaths in the real-time record, by phase of the war.**

{{TABLE:table1_deaths_by_phase}}

*Note. Deaths recorded each day in the dataset's daily death record. "Iran" includes civilian and military deaths. "Lebanon" is all deaths.*

![**Figure 1. Killed early.** (A) Deaths recorded each day; the first 40 days are shaded. (B) Share of each group's deaths already recorded as the war went on. The dotted diagonal shows what an evenly paced war would look like.](../output/figures/fig1_killed_early.png){width=100%}

## 2. Left damaged

The dataset holds {{n_health_figures}} reports of harm to health care, water, power and medical supply (Figure 2; all are listed in Supplementary Table S1). Read in date order, they follow the same clock as the deaths.

**In Iran, the damage was reported in the first 40 days.** By Day 15, reporting attributed to Iran's Health Ministry and Red Crescent described {{hosp_d15}} major hospitals damaged and 12 out of action. By Day 39 the Iranian Red Crescent reported {{iran_fac_d39}} health, medical and emergency facilities damaged. Its latest figure in the dataset is {{iran_fac_final}} facilities and 42 ambulances damaged, with seven hospitals evacuated. So {{iran_fac_share_d39}} of the facility damage on record had been reported by Day 39, the same weeks in which {{iran_early_share}} of Iranian deaths were recorded. Other sources counted differently, with fewer, verified attacks. The World Health Organization (WHO), for example, reported {{who_iran_d45}} verified attacks on health care in Iran by Day 45. All of them date the damage to the same weeks.

**In Lebanon, harm to health care continued with the killing.** By Day 69 the WHO had verified {{lb_attacks}} attacks on health care in Lebanon. The Lebanese health ministry's count of health workers killed rose from more than {{lb_hw_0}} on Day {{lb_hw_day0}} to {{lb_hw_1}} on Day {{lb_hw_day1}}.

**Harm to water and supply reached beyond the main fighting.** On Day 11 the International Committee of the Red Cross reported 30–40% of the electricity grid offline in western Iran and hospitals running on backup generators. After Day 40, the WHO's regional emergency supply hub in Dubai was put on hold (Day 45). On Day 140 the intake of the Bonji desalination plant in southern Iran was destroyed, cutting drinking water to about {{bonji_people}} people in 20 villages.

![**Figure 2. Left damaged.** Deaths recorded each day in Iran and Lebanon, set against selected dated reports of harm to health care and to water, power and medical supply (all reports are in Supplementary Table S1). The first 40 days are shaded. D = day of the war.](../output/figures/fig2_left_damaged.png){width=100%}

## 3. Counted short

**The record counts deaths on strike days.** {{n_strike_days}} of the 170 days ({{share_strike_days}}) had a recorded strike on Iran. Those days hold {{iran_on_strike}} of the {{iran_total}} Iranian deaths in the record ({{iran_on_strike_share}}; Figure 3A). Iranian deaths averaged {{iran_mean_strike}} per day on strike days and {{iran_mean_nonstrike}} on other days (difference {{iran_strike_diff}}; 95% confidence interval {{iran_strike_ci}}).

**When the strikes paused, the count stopped.** Across the {{cf_days}}-day First Ceasefire, which included {{cf_strike_days}} days of limited strikes on military sites and ships, the record holds {{cf_iran}} Iranian deaths and {{cf_iran_civ}} Iranian civilian deaths (Figure 3B). Over the same days the dataset recorded {{cf_harm_reports}} reports of harm to health care or medical supply: {{cf_harm_lebanon}} in Lebanon and {{cf_harm_other}} affecting Iran or the region.

A record built in this way captures deaths reported as caused by a strike, on the day of the strike. A death from a missed dialysis session, a birth without a skilled attendant or illness from unsafe water happens later, and is recorded, if at all, as an ordinary medical death. Such deaths cannot appear in it.

![**Figure 3. Counted short.** (A) Share of the 170 days that were strike days, and share of recorded Iranian deaths that fell on them. (B) Cumulative Iranian deaths in the real-time record. Ticks below the axis mark strike days; triangles mark reports of harm to health care, water or supply affecting Iran or the region.](../output/figures/fig3_counted_short.png){width=100%}

# Discussion

## What the record shows

Read on its own terms, the IranWar.ai record tells a simple story. Most of the recorded killing happened in the first six weeks. Iran's health system was damaged in those same weeks, so it met its largest wave of casualties while it was itself under attack. And the record, built from daily reports of who was killed by which strike, falls silent when the strikes stop, even though the damage that goes on killing people does not.

The first finding has a practical meaning. Measures to protect civilians, such as ceasefires, limits on targets near hospitals and pre-positioned medical supplies, do most good when they arrive in the first weeks. In this war, four in five recorded deaths had already occurred by Day 40.

## The same deaths, counted again

How does the real-time record compare with the figures published since? Table 2 sets them side by side.

**Table 2. The IranWar.ai real-time record beside figures published since.**

{{TABLE:table2_record_vs_published}}

*Note. Real-time record: deaths in the IranWar.ai daily record, Days 1–170. Published figures were located online and accessed on 2 December 2026; sources are listed under "Published sources" in the References. Differences are relative to the real-time record. The Iran row compares figures for roughly the same period, since the record holds almost no Iranian deaths after Day 40.*

Three patterns stand out. For all Iranian deaths, the real-time record sits close to the main published counts, within about 15%. Yet nine months on, we could find no definitive total published by the government of Iran. Its own bodies gave different figures within a week of each other: 3,375 identified victims from the Legal Medicine Organization and 3,468 "martyrs" from the Foundation of Martyrs [P1]. For Iranian civilians the gap is large. The record labels {{civ_share_record}} of Iranian dead as civilians; the monitoring group HRANA counted at least {{ext_hrana_civ}} civilians, {{ext_civ_ratio}} times as many [P1]. The dataset itself shows why. Its own humanitarian records note Amnesty International's finding that {{minab_killed}} people, mostly schoolgirls, were killed by a single strike on a school in Minab on Day 1, yet its daily record lists {{minab_day1_civ}} Iranian civilian deaths for that day. In Lebanon, the health ministry's running total had reached {{ext_leb_aug}} five days after our study period ended, {{ext_leb_diff}} above the real-time record, and {{ext_leb_nov}} by November [P2, P3]. A running total keeps adding deaths that are confirmed later: bodies recovered, the wounded who die and corrections. A same-day record does not.

## Revised for accuracy, revised for advantage

Official numbers change after the fact. Sometimes this makes them more accurate. In April, the WHO found that a "glitch" in its surveillance system had entered some attacks on health care in Iran twice; it fixed the error and published the corrected count of 23 [P4]. The Lebanese ministry's rising total is another honest revision, a count catching up with the dead.

Other revisions are harder to read. In July the Pentagon's public database of US military deaths fell from 18 to 14 overnight, effectively removing four troops killed since fighting resumed; the department cited "temporary data disruptions" [P5]. In September the Washington Post reported, citing six officials, that internal figures showed 22 or 23 deaths [P6]. The Defense Secretary called the report "a complete lie" [P7]. Within weeks the public count rose to 21, and then to 23 [P7, P8]. On the Iranian side, state bodies have published competing totals with no civilian breakdown, while monitoring groups abroad, with their own incentives, published higher ones. The dataset carried Iranian totals ranging from {{ds_ir_min}} to {{ds_ir_max}}.

The numbers alone cannot tell us which revisions were honest corrections and which were managed. The original IranWar.ai paper argued that discrepancies like these should be read "as political facts before reading them as errors" [1]. Each one records who was counting, with what access and with what interest in the answer. What a frozen, dated record can do is show that a number moved, when it moved and in which direction. Without such a record, a revised figure simply replaces the old one, and the change disappears.

## Daily open-source records in the age of AI agents

The record studied here was assembled by AI agents that read open sources every day, working under human review. This is quickly becoming the normal way the first draft of events is written. It happens in newsrooms, in markets, in humanitarian operations and in intelligence work, often without the reader knowing that a machine compiled what they are reading. The original IranWar.ai paper described the resulting "information flood" as having two layers [1]. One is structural: information is produced faster than anyone can check it. The other is strategic: actors deliberately exploit that speed.

We expect three consequences. First, the real-time count will increasingly become the anchor. Whoever records first frames what everyone else believes, and official figures will arrive later as revisions to it rather than as the first word. Second, retrospective revision will become a quieter and more powerful lever. A number changed months later, after attention has moved on, will rarely be noticed unless someone kept the earlier version. Third, the records will feed on themselves. AI systems will summarise these records, and those summaries will train the next systems. Each step strips away the source and the caveat, a loop that can steadily distort what models learn [3].

The defence is not a better number. It is a better record: frozen at regular intervals, dated, sourced, and kept with the competing counts beside it, so that a person or a machine can always ask where a number came from and how it changed. The IranWar.ai dataset was built as an experiment in this kind of transparency [1]. This paper is a small test of it. The same record that undercounts deaths also shows exactly how, and where to look for the rest.

## What the record cannot count

The deaths outside the record, the indirect deaths, cannot be measured from these data. Studies of earlier wars give a sense of their scale. In most conflicts since the 1990s, indirect deaths have outnumbered direct deaths by three to 15 times, and four indirect deaths for each direct death has been described as a reasonable average [4, 5]. The ratio has been lower where violence was intense and infrastructure relatively well developed, as in Iraq after 2003, where most excess deaths were violent [4, 6]. Iran resembles that case more than it resembles the low-income settings behind the higher ratios. Applied to the {{direct_iran}} Iranian deaths in the record, a ratio of 0.5 indirect deaths per direct death would mean {{sc_low}} deaths outside the record; the 4:1 average would mean {{sc_avg}}. These are illustrations, not estimates. Only a survey of households after the war can measure the true number [7].

## Limitations

The real-time record is a compilation of released reports, not a death registry. Its daily values are estimates, many rounded, and the dataset rates them as medium confidence. Its civilian and military labels for Iran should not be relied on. The health-system reports describe reported harm, not a full census, and come partly from parties to the conflict. Strike days are defined for Iran only. The study shows when things happened, not why. The published figures in Table 2 were located online, and later releases may change them.

# Conclusion

In the first 170 days of the 2026 US–Iran war, most of the recorded killing happened in six weeks. These were the same six weeks in which Iran's health system was damaged. The real-time record that measures the war counts deaths on the day of a strike, so it cannot see the deaths that follow from that damage. Official numbers published since differ from it and have been revised up and down. Every toll from this war is a floor. Every count should carry its source and its date, and a frozen copy should be kept, so that the record of a war cannot be quietly rewritten.

# Declarations

**Ethics approval and consent to participate.** Not applicable: the study uses public, aggregate records and no individual-level data.

**Consent for publication.** Not applicable.

**Availability of data and materials.** The dataset (release v1.2), analysis code and all derived files are openly available at github.com/jethomasphd/WarTheater (`ResearchData/releases/v1.2/` and `ResearchData/Paper2/`). The published figures in Table 2 are listed with their web addresses in `ResearchData/Paper2/data/external_figures.csv`.

**Competing interests.** [To be confirmed by the authors at submission.]

**Funding.** [To be confirmed by the authors at submission.]

**Authors' contributions.** EOM conceived the three-finding framing, drafted the clinical interpretation and wrote the first draft. JET designed the analysis, built the dataset and the reproducible pipeline, and revised the manuscript. Both authors read and approved the final manuscript. [Authors to confirm.]

**Acknowledgements.** We thank the IranWar.ai dataset contributors, A. Alpysbekova, N. Masara and P. Sharma.

# References

1. Thomas JE, Alpysbekova A, Osei Mensah E, Masara N, Sharma P. IranWar.ai: an open-source event-level dataset of the 2026 US–Iran conflict. Preprint; 13 May 2026. github.com/jethomasphd/WarTheater.
2. IranWar.ai Research Agenda, Paper 1. Reciprocity without a lag: contemporaneous coupling and regime-contingent escalation in the 2026 US–Iran war. Working paper; 2026. github.com/jethomasphd/WarTheater, ResearchData/Paper1.
3. Shumailov I, Shumaylov Z, Zhao Y, Papernot N, Anderson R, Gal Y. AI models collapse when trained on recursively generated data. Nature. 2024;631(8022):755–759.
4. Geneva Declaration Secretariat. Global Burden of Armed Violence. Geneva: Geneva Declaration Secretariat; 2008. Chapter 2, The many victims of war: indirect conflict deaths.
5. Khatib R, McKee M, Yusuf S. Counting the dead in Gaza: difficult but essential. Lancet. 2024;404(10449):237–238.
6. Hagopian A, Flaxman AD, Takaro TK, Esa Al Shatari SA, Rajaratnam J, Becker S, et al. Mortality in Iraq associated with the 2003–2011 war and occupation: findings from a national cluster sample survey by the University Collaborative Iraq Mortality Study. PLoS Med. 2013;10(10):e1001533.
7. Checchi F, Roberts L. Documenting mortality in crises: what keeps us from doing better? PLoS Med. 2008;5(7):e146.

**Published sources** (accessed 2 December 2026)

- P1. Agence France-Presse. Iran reports 3,468 dead in war with US, Israel: official. Arab News, 18 April 2026. arabnews.com/node/2640414/middle-east
- P2. Israeli strikes push up Lebanon's death toll, deepen economic strain. CGTN, 22 August 2026. news.cgtn.com
- P3. Lebanon says death toll from Israeli aggression rises to 8,957. SANA, 6 November 2026. sana.sy/en/middle-east/2356453
- P4. World Health Organization Regional Office for the Eastern Mediterranean. Middle East situation report 4, 2 April 2026. emro.who.int
- P5. Pentagon lowers count of Iran war dead and wounded, sparking questions. ABC News / Good Morning America, 25 July 2026. goodmorningamerica.com
- P6. Robertson N, Copp T, Strobel WP, Horton A. More U.S. troops have died amid Iran war than Pentagon has disclosed publicly. The Washington Post, 18 September 2026.
- P7. Copp T, Robertson N, Horton A, Strobel WP. Pentagon raises official toll of troops who died during war with Iran to 21. The Washington Post, 10 October 2026.
- P8. Pentagon Iran war troop deaths. Stars and Stripes, 29 October 2026. stripes.com

# Supplementary Table S1

**Table S1. Every report of harm to health care, water, power and medical supply in the dataset's humanitarian and infrastructure-damage records.**

{{TABLE:tableS1_health_system_record}}

*Note. Record: the dataset record each row is copied from; the analysis checks the quoted text on every run. Reports are shown as recorded, with the source the record names, and are not reconciled. Some are unverified claims. Items dated ≤170 come from cumulative inventory records of the Day-170 release that do not state when they were compiled.*

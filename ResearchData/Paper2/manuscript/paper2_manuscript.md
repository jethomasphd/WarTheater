---
title: "Killed early, left damaged, counted short: deaths and health-system harm in the first 170 days of the 2026 US–Iran war"
---

**Eugene Osei Mensah, BSN, RN**^1^ and **Jacob E. Thomas, MA, PhD**^1^

^1^ [Affiliation to be completed at submission]

Corresponding author: Jacob E. Thomas [contact to be completed at submission]

Article type: Original research · Word count (main text, excluding tables, figure legends and references): 3,538

Data: IranWar.ai Event-Level Research Dataset, release v1.2 (Days 1–170; 28 February–16 August 2026). Code and data: github.com/jethomasphd/WarTheater, `ResearchData/Paper2/`.

# Abstract

**Background.** Wars kill directly, through violence, and indirectly, through damage to health care, water and power. Public tolls usually capture only direct deaths. Using an open dataset compiled in real time, we asked when the recorded deaths of the 2026 US–Iran war occurred, when harm to the health system was reported, and what the real-time death record can capture.

**Methods.** Descriptive time-series study of Days 1–170 (28 February–16 August 2026) using the frozen v1.2 IranWar.ai Event-Level Research Dataset: its daily death record for five groups (6,213 deaths), 33 death totals published by named institutions and 26 reports of harm to health care, water, power and medical supply, all copied verbatim from its humanitarian and infrastructure-damage records; and its coded strike file. We compared mean daily deaths between periods with autocorrelation-robust 95% confidence intervals, set the record beside institutional totals, and applied published indirect-to-direct death ratios as scenarios.

**Results.** The first 40 days (23.5% of the period) held 79.6% of recorded deaths and 98.7% of Iranian deaths; deaths averaged 123.6 per day, against 9.8 afterwards (difference 113.8; 95% CI 86.1 to 141.6). In Lebanon, 1,212 deaths followed Day 40. Health-system harm followed the same clock: 307 of the 309 damaged Iranian health facilities in the latest Red Crescent figure (99.4%) had been reported by Day 39, while in Lebanon health workers killed rose from more than 100 to 127 between Days 49 and 93. Of Iranian deaths in the record, 98.1% fall on the 40.0% of days with a recorded strike, and only 3 fall in the 89-day ceasefire. For Iranian civilians the record holds less than a third of the count of the monitoring group HRANA (522 vs 1,701 by Day 39); Lebanon's health-ministry total ran 24% above the record by Day 95. Published ratios imply 1,583 (0.5:1) to 12,664 (4:1) indirect deaths in Iran.

**Conclusions.** Most recorded killing happened in six weeks, the same weeks in which the health system was damaged. Because the record counts deaths on the day of a strike, it cannot see the deaths that follow from that damage. Tolls from this war are floors and should be reported with source and date.

**Keywords:** armed conflict; civilian mortality; attacks on health care; indirect mortality; water and sanitation; mortality surveillance; Iran; Lebanon.

# Key messages

- Four in five deaths recorded in the first 170 days of the war happened in the first 40. For Iran the figure is 98.7%.
- Iran's health system was damaged in the same weeks: 307 of 309 damaged health facilities had been reported by Day 39. In Lebanon, where the killing went on, so did the killing of health workers.
- The public death record counts people killed on the day of a strike. It cannot count people who die later because hospitals, water and power were damaged. Every death toll from this war is a floor, not a total.

# Background

A war kills people in two ways. Some die directly: a strike hits a building and the people inside are killed. Others die indirectly, weeks or months later, because the hospital that would have treated them is damaged, the water plant that supplied them is destroyed, or the road to the clinic is closed [1–3]. Direct deaths are usually counted, often on the day they occur. Indirect deaths are rarely counted as war deaths at all, because by the time they happen they look like ordinary medical deaths [4].

In most conflicts studied since the 1990s, indirect deaths have outnumbered direct deaths, by between three and 15 times [5]. The ratio is lower where violence is intense and infrastructure is well developed: a national household survey in Iraq found that more than 60% of excess deaths between 2003 and 2011 were violent [6]. Which ratio applies depends on what happens to the systems people rely on to survive. Health systems absorb shocks only while they keep their staff, supplies, power and buildings [7], and sustained bombardment removes exactly those things. For this reason the World Health Organization monitors attacks on health care as a distinct harm of war [8].

Public reporting of war deaths rarely reflects this. Tolls are compiled in real time from ministry bulletins, monitoring groups and news reports; they rise as deaths are confirmed, and they differ between sources. The debate over how many people have died in Gaza shows how quickly a documented count and a plausible total can diverge once indirect deaths are considered [9].

The 2026 US–Iran war offers an unusual opportunity to examine these questions with daily data. It is the first sustained interstate air war of its size to have been tracked openly, every day, at the level of individual events, from its first hours [10]. The IranWar.ai dataset records each day's deaths as they were released, alongside the casualty totals and health-system figures published by named institutions. Here the dataset is the object of study: what it recorded, when, and what that implies about what it could not record.

We asked three questions, one for each finding:

1. **When did the recorded deaths occur?** (Finding 1: killed early.)
2. **When was harm to the health system, and to the water, power and supply lines it depends on, reported?** (Finding 2: left damaged.)
3. **What does the real-time death record capture, and what lies outside it?** (Finding 3: counted short.)

# Methods

## Study design and data source

This is a descriptive time-series study. The unit of analysis is the conflict day; Day 1 is 28 February 2026, and the study covers Days 1–170 (to 16 August 2026). All analyses use the frozen v1.2 release of the IranWar.ai Event-Level Research Dataset (4,612 event records; [10, 11]). The pipeline checks the release's checksum before running, so the results reproduce exactly whatever later releases contain.

The dataset was compiled in real time by the IranWar.ai public dashboard from more than 60 source streams, including official statements, United Nations agencies, the Red Cross and Red Crescent, independent monitoring groups and news agencies [10]. Deaths entered it as they were released, some on the day and some later. We treat that record as the source of truth. Where the real-time record and the later totals published by named institutions differ, we report the difference; we do not adjust either.

## The five processing decisions

The full analysis rests on five decisions, which are listed here in full. The code applies these and nothing else.

1. **Release.** The frozen v1.2 release, Days 1–170.
2. **Deaths.** The dataset's 850 daily death records (five groups × 170 days): Iranian civilians, Iranian military, Lebanon (all deaths, not divided into civilians and combatants), US military and Israeli military. Each is the number of deaths recorded *on that day* (not a running total), used exactly as recorded. We call the resulting daily series the **real-time record**. Iranian deaths are the civilian and military records added together; the civilian record is examined separately only in Finding 3.
3. **Strike days.** A strike day is a day on which the dataset's coded strike file records at least one US or Israeli strike location in Iran as active (68 of 170 days). No equivalent coded file exists for strikes in Lebanon.
4. **Phases.** The four phases defined in Paper 1 of this series [12]: Major Combat (Days 1–40), First Ceasefire (Days 41–129), Resumption (Days 130–152) and Diplomatic Pause (Days 153–170). "The first 40 days" means Major Combat.
5. **Death totals and the health-system record.** We read all 65 records in the dataset classed as humanitarian or infrastructure-damage events and copied out two kinds of item. The first was every cumulative death total (all deaths, or civilians) that a record attributes to a named institution: a government body or official, UN agency, Red Cross or Red Crescent body, or monitoring organisation (33 totals). Figures credited only to news outlets, totals the record does not attribute, and repeats of an earlier figure were not used, and ranges were entered at their lower value. The second was every report of harm to health care (damage, attacks, closures, evacuations, health workers killed), to water or power supplies serving civilians, or to medical supply, whoever reported it (26 reports, the *health-system record*). Each item is stored with its dataset event identifier and a verbatim quotation. The pipeline confirms on every run that each quotation is still present in its record. Each item is dated to the day it refers to: the date stated in the record where one is given (for example, "by March 17"), and otherwise the day of the record.

## Analysis

We used four plain tools.

- **Shares.** For each phase, its share of the 170 days and its share of recorded deaths; and, day by day, the cumulative share of deaths already recorded.
- **Difference in mean daily deaths.** We compared mean deaths per day between two sets of days (Days 1–40 against Days 41–170, and strike days against other days). Each comparison is a regression of daily deaths on a 0/1 indicator; the coefficient is the difference in means. Because a deadly day tends to follow a deadly day, we report 95% confidence intervals and p-values from Newey–West standard errors with a seven-day window [13], which allow for that correlation.
- **Side-by-side comparison.** For each institution-reported death total, we set beside it the real-time record's cumulative total on the same day, and report the difference as a percentage of the record.
- **Scenarios.** Indirect deaths cannot be observed in these data. To show the scale they could reach, we multiplied the recorded direct deaths by four published indirect-to-direct ratios: 0.5:1, close to the Iraq 2003–2011 national survey (more than 60% of excess deaths violent) [6]; 3:1 and 15:1, the range seen in most conflicts since the 1990s [5]; and 4:1, which the Geneva Declaration Secretariat described as a "reasonable average estimate" for contemporary conflicts [5]. The same source notes that its lowest ratios arose where violence was intense and infrastructure relatively well developed, as in Iraq [5]. We report all four ratios and do not choose between them.

We did not build a composite index of health-system damage, interpolate between reported figures, or model how the deadliness of strikes changed with damage. There are too few reported damage figures (three to five per series) to support such models: any curve drawn between so few points is an assumption, and the results of such models depend on how it is drawn. We did not attempt to estimate indirect deaths from these data.

## Reproducibility

One command (`bash run_all.sh`) rebuilds the analysis files, every table, every figure and this manuscript from the frozen release in under a minute. Every number in the text is inserted from the analysis outputs rather than typed, so the text cannot drift from the results. The computation involves no random elements and needs no network access.

## Ethics

The study uses publicly released, aggregate records of deaths and events. It involves no contact with people and no individual-level data, and did not require ethical review.

# Results

## Finding 1: Killed early

The real-time record holds 6,213 deaths over the 170 days: 3,166 Iranian (543 recorded as civilian and 2,623 as military), 2,993 Lebanese, 20 US military and 34 Israeli military.

Most of them were recorded early (Table 1; Figure 1). Major Combat, Days 1–40, made up 23.5% of the period but held 79.6% of the deaths (4,944 of 6,213). Half of all deaths had been recorded by Day 21, and 80% by Day 42. Deaths averaged 123.6 per day in Days 1–40 and 9.8 per day in Days 41–170, a difference of 113.8 deaths per day (95% CI 86.1 to 141.6; p < .001): about 12.7 times as many deaths per day in the first 40 days as in the 130 that followed.

**Table 1. Deaths in the real-time record, by phase of the war.**

| Phase | Days | Share of the 170 days | Deaths recorded | Share of all deaths | Deaths per day, mean | Iranian deaths (share of Iran's total) | Lebanese deaths (share of Lebanon's total) |
|----------------|----------|---------:|---------:|---------:|---------:|-------------:|-------------:|
| Major Combat | 1–40 | 23.5% | 4,944 | 79.6% | 123.6 | 3,125 (98.7%) | 1,781 (59.5%) |
| First Ceasefire | 41–129 | 52.4% | 1,215 | 19.6% | 13.7 | 3 (0.1%) | 1,200 (40.1%) |
| Resumption | 130–152 | 13.5% | 43 | 0.7% | 1.9 | 38 (1.2%) | 1 (0.0%) |
| Diplomatic Pause | 153–170 | 10.6% | 11 | 0.2% | 0.6 | 0 (0.0%) | 11 (0.4%) |
| All 170 days | 1–170 | 100.0% | 6,213 | 100.0% | 36.5 | 3,166 (100.0%) | 2,993 (100.0%) |

*Deaths are those recorded each day in the dataset's daily death record for five groups (Iranian civilians and military, Lebanon, US military, Israeli military). Shares of deaths are shares of the 6,213 recorded over Days 1–170.*

For Iran the concentration was nearly complete. By Day 40 the record held 3,125 of its 3,166 Iranian deaths (98.7%); half had been recorded by Day 15. Iranian deaths averaged 78.1 per day in Days 1–40 and 0.3 afterwards (difference 77.8; 95% CI 59.4 to 96.2). Across the 89 days of the First Ceasefire the record holds 3 Iranian deaths. The institutional counts in the dataset agree on this timing: HRANA's count of 3,636 Iranian deaths was reached by Day 39, and the Legal Medicine Organization's forensic count of 3,375 was published for Day 52.

Lebanon was different. The record holds 59.5% of Lebanese deaths by Day 40 and 1,212 after it, an average of 13.5 deaths per day through the First Ceasefire, which did not end the fighting in Lebanon. The war's deadliest day in the record, Day 40 (257 deaths, 254 of them in Lebanon), was the last day of Major Combat. Lebanese deaths averaged 44.5 per day in Days 1–40 and 9.3 afterwards (difference 35.2; 95% CI 21.9 to 48.5).

![**Figure 1. Killed early.** (A) Deaths recorded each day, by group; Days 1–40 (Major Combat) are shaded, and dotted lines mark the start of each later phase. (B) Share of each group's deaths already recorded, against the share of the 170 days elapsed; the dotted diagonal is what an evenly paced war would look like.](../output/figures/fig1_killed_early.png){width=100%}

## Finding 2: Left damaged

The dataset's 65 humanitarian and infrastructure-damage records contain 26 reports of harm to health care, water, power and medical supply (Table 2; Figure 2). Read in date order, they follow the same clock as the deaths.

**In Iran, the damage was reported in the first 40 days.** By Day 15, Iranian Health Ministry and Red Crescent reporting described 31 major hospitals damaged and 12 rendered inactive. The International Committee of the Red Cross (ICRC) reported 25 hospitals damaged and nine out of service on Day 28; the UN Office for the Coordination of Humanitarian Affairs (OCHA) counted 334 health and emergency centres damaged as of Day 35; and on Day 39 the Iranian Red Crescent reported 307 health, medical and emergency facilities damaged. The latest Iranian Red Crescent figure in the dataset is 309 facilities and 42 ambulances damaged, with seven hospitals evacuated. By Day 39, therefore, 307 of those 309 facilities (99.4%) had already been reported damaged, matching the 98.7% of Iranian deaths recorded by Day 40. The sources count different things (hospitals or all facilities; attacks or damage) and do not agree on numbers. The World Health Organization's verified attacks on health care in Iran rose only from 13 (Day 15) to 23 (Day 45). Every series nonetheless dates the damage to the same weeks.

**In Lebanon, harm to health care continued with the killing.** By Day 69 the World Health Organization had verified 152 attacks on health care in Lebanon, with 103 deaths, and reported three hospitals and 41 primary health centres closed. The Lebanese health ministry's count of health workers killed rose from more than 100 on Day 49 to 127 on Day 93 (the UN reported at least 103 on Day 73). Over the same 44 days the real-time record added 671 Lebanese deaths.

**Harm to water, power and medical supply reached beyond the fighting.** On Day 11 the ICRC reported 30–40% of the electricity grid offline in western Iran, water treatment disrupted in Ahvaz and Kermanshah, and hospitals running on backup generators. After Day 40, the World Health Organization's Dubai emergency logistics hub was put on hold (Day 45), and the Iranian Red Crescent said that a seized cargo ship had been carrying lifesaving medical supplies (Day 55; unverified). On Day 140, in the July resumption, the intake of the Bonji desalination plant near Jask was destroyed, leaving about 10,000 people in 20 villages without drinking water. In the same days Iranian strikes set two Kuwaiti power-and-desalination plants ablaze, in a country that draws about 90% of its drinking water from desalination. Of the 26 reports, 13 refer to days after Day 40, not counting three undated items from cumulative inventory records.

**Table 2. The health-system record: every report of harm to health care, water, power and medical supply in the dataset's humanitarian and infrastructure-damage records.**

| Day | Date | Area | What was reported | Reported by | Record |
|----------|----------|-------------------------|----------------------------------|----------------------------------|----------|
| 11 | 10 Mar | Water and power | 30–40% of the grid offline in western Iran; water treatment disrupted in Ahvaz and Kermanshah | ICRC | EVT-0060 |
| 11 | 10 Mar | Water and power | Hospitals running on backup generators | ICRC | EVT-0060 |
| 13 | 12 Mar | Health care, Iran | Hospital in Ahvaz hit, 12 patients and staff killed (claim; disputed) | Iranian state television (disputed by the Pentagon) | EVT-0077 |
| 15 | 14 Mar | Health care, Iran | 31 major hospitals damaged, 12 rendered inactive | Iran Health Ministry / Red Crescent reporting | EVT-0094 |
| 15 | 14 Mar | Health care, Iran | 13 attacks on health care verified | WHO | EVT-0094 |
| 28 | 27 Mar | Health care, Iran | 25 hospitals damaged, 9 out of service | ICRC | EVT-0273 |
| 29 | 28 Mar | Health care, Iran | 13+ hospitals or health facilities attacked; 6 evacuated | WHO | EVT-0287 |
| 35 | 03 Apr | Health care, Iran | 334 health and emergency centres damaged | OCHA | EVT-0455 |
| 39 | 07 Apr | Health care, Iran | 307 health, medical and emergency facilities damaged | Iranian Red Crescent | EVT-0390 |
| 39 | 07 Apr | Health care, Iran | 20+ attacks on health care verified, at least 9 deaths | WHO | EVT-0390 |
| 45 | 13 Apr | Medical supply and access | WHO Dubai emergency logistics hub on hold (regional insecurity) | WHO | EVT-0457 |
| 45 | 13 Apr | Health care, Iran | 23 attacks on health care verified | WHO | EVT-0455 |
| 49 | 17 Apr | Health care, Lebanon | More than 100 paramedics and health workers killed | Lebanese Health Ministry | EVT-0498 |
| 51 | 19 Apr | Health care, Lebanon | Lebanese Red Cross paramedic killed | Lebanese authorities | EVT-0506 |
| 55 | 23 Apr | Medical supply and access | Seized cargo ship said to carry lifesaving medical supplies (unverified) | Iranian Red Crescent (unverified claim) | EVT-0548 |
| 62 | 30 Apr | Health care, Lebanon | 3 paramedics among 28 killed in southern Lebanon | News reports (Reuters, CNN, NNA, Al Jazeera) | EVT-0633 |
| 69 | 07 May | Health care, Lebanon | 152 attacks on health care verified, 103 deaths | WHO | EVT-0680 |
| 69 | 07 May | Health care, Lebanon | 3 hospitals and 41 primary health centres closed; 16 hospitals damaged | WHO | EVT-0680 |
| 73 | 11 May | Health care, Lebanon | At least 103 health workers killed | UN | EVT-0723 |
| 93 | 31 May | Health care, Lebanon | 127 health-care workers killed | Lebanese Health Ministry | EVT-0902 |
| 94 | 01 Jun | Health care, Lebanon | Strike near a hospital in Tyre; UN 'deeply alarmed' | UN | EVT-0909 |
| 140 | 17 Jul | Water and power | Bonji (Jask) desalination intake destroyed; ~10,000 people in 20 villages lost drinking water | Not attributed in the record | EVT-3311 |
| 140 | 17 Jul | Water and power | Two Kuwaiti power-and-desalination plants set ablaze (Kuwait draws ~90% of drinking water from desalination) | Not attributed in the record | EVT-1019 |
| ≤170 | by 16 Aug | Health care, Iran | 309 health facilities and 42 ambulances damaged; 7 hospitals evacuated | Iranian Red Crescent | EVT-3304 |
| ≤170 | by 16 Aug | Water and power | Partial power blackouts in Tehran and Karaj | Iran energy minister | EVT-3304 |
| ≤170 | by 16 Aug | Water and power | Grid disruptions across western Iran; civilian blackouts in several provinces | Not attributed in the record | EVT-3306 |

*Record: the dataset event identifier from which each row is copied; the pipeline checks the quoted text on every run. Items are shown as reported, with the source the record names, and are not reconciled: sources count different things, and some reports are unverified claims. Items dated ≤170 come from cumulative inventory records of the Day-170 release that do not state when they were compiled.*

![**Figure 2. Left damaged.** Deaths recorded each day in Iran and Lebanon, set against selected dated reports of harm to health care and to water, power and medical supply from the health-system record (Table 2). Days 1–40 are shaded. D = day of the war. In Iran, deaths and reported health-facility damage both fall almost entirely within Days 1–40. In Lebanon both continued through the First Ceasefire.](../output/figures/fig2_left_damaged.png){width=100%}

## Finding 3: Counted short

**The real-time record counts deaths on strike days.** 68 of the 170 days (40.0%) had a recorded strike on Iran. Those days hold 3,106 of the 3,166 Iranian deaths in the record (98.1%), and 98.2% of Iranian civilian deaths. Iranian deaths averaged 45.7 per day on strike days and 0.6 on other days (difference 45.1; 95% CI 20.6 to 69.6; p < .001). During the 89-day First Ceasefire, which included 16 days with limited strikes on military sites and tankers, the record holds 3 Iranian deaths and 0 Iranian civilian deaths. A record built in this way captures deaths reported as caused by a strike, on the day of the strike. A death from a missed dialysis session, an unattended delivery or diarrhoeal illness after a water plant is destroyed happens later and is recorded, if at all, as a medical death. Such deaths cannot appear in it.

**The record sits among the institutional counts, and is lowest for civilians** (Table 3; Figure 3). The total Iranian deaths reported by named institutions ranged from 1,444 to 7,650. Near the end of Major Combat, Iran's Health Ministry reported 2,076, HRANA 3,636 and Hengaw 7,650, a 3.7-fold spread within two days; the real-time record stood at 3,122. For all Iranian deaths, then, the record lies inside the range of institutional counts. For Iranian civilians it lies below every one of them: 522 civilian deaths by Day 39, against HRANA's 1,701 (3.3 times as many) and Hengaw's 1,030. A single incident shows the gap. On Day 1, a US strike on a girls' elementary school in Minab killed 168 people, mostly schoolchildren, according to Amnesty International's investigation recorded in the dataset; the real-time record holds 5 Iranian civilian deaths for that day.

**Running totals rise after the day.** In Lebanon the real-time record and the health ministry's running total agreed early in the war: 825 against 826 on Day 16. They then diverged as the ministry added deaths confirmed after the day they occurred; the dataset's records describe the ministry's total rising with debris recovery and upward revisions. By Day 95 the ministry's total was 3,433, 24% above the record's 2,764.

**Table 3. The real-time record beside institution-reported death totals on the same day.**

| Who | As of | Reported by | Institution figure | Real-time record | Difference | Record |
|--------------|---------------|----------------------------------|----------:|---------:|---------:|----------|
| Iran | Day 15 (14 Mar) | Iran Health Ministry | 1,444 | 1,595 | −9% | EVT-0094 |
| Iran | Day 18 (17 Mar) | HRANA | 3,114 | 1,816 | +71% | EVT-0287 |
| Iran | Day 18 (17 Mar) | Hengaw | 5,300 | 1,816 | +192% | EVT-0157 |
| Iran | Day 29 (28 Mar) | Iran deputy UN representative | 1,750 | 2,517 | −30% | EVT-0287 |
| Iran | Day 39 (07 Apr) | HRANA | 3,636 | 3,122 | +16% | EVT-0455 |
| Iran | Day 39 (07 Apr) | HRANA | 3,540 | 3,122 | +13% | EVT-0390 |
| Iran | Day 39 (07 Apr) | Iran Health Ministry | 2,076 | 3,122 | −34% | EVT-0390 |
| Iran | Day 40 (08 Apr) | Hengaw | 7,650 | 3,125 | +145% | EVT-0455 |
| Iran | Day 45 (13 Apr) | Iran Health Ministry | 2,000 | 3,125 | −36% | EVT-0455 |
| Iran | Day 52 (20 Apr) | Iran Legal Medicine Organization | 3,375 | 3,125 | +8% | EVT-0521 |
| Iran | Day 54 (22 Apr) | Iran Health Ministry | 3,375 | 3,125 | +8% | EVT-0531 |
| Iran civilians | Day 7 (06 Mar) | Iranian Red Crescent / state media | 400 | 112 | +257% | EVT-0043 |
| Iran civilians | Day 13 (12 Mar) | Iranian authorities | 800 | 238 | +236% | EVT-0080 |
| Iran civilians | Day 18 (17 Mar) | HRANA | 1,354 | 299 | +353% | EVT-0287 |
| Iran civilians | Day 18 (17 Mar) | Hengaw | 511 | 299 | +71% | EVT-0157 |
| Iran civilians | Day 39 (07 Apr) | HRANA | 1,701 | 522 | +226% | EVT-0455 |
| Iran civilians | Day 40 (08 Apr) | Hengaw | 1,030 | 523 | +97% | EVT-0455 |
| Lebanon | Day 16 (15 Mar) | Lebanese Health Ministry | 826 | 825 | +0% | EVT-0102 |
| Lebanon | Day 49 (17 Apr) | Lebanese Health Ministry | 2,294 | 2,072 | +11% | EVT-0498 |
| Lebanon | Day 69 (07 May) | Lebanese Health Ministry | 2,727 | 2,239 | +22% | EVT-0680 |
| Lebanon | Day 80 (18 May) | Lebanese Health Ministry | 3,020 | 2,373 | +27% | EVT-0795 |
| Lebanon | Day 95 (02 Jun) | Lebanese Health Ministry | 3,433 | 2,764 | +24% | EVT-0911 |

*"Real-time record" is the cumulative sum of the dataset's daily death record through the stated day. Record: the dataset event identifier. "Difference" is the institution figure minus the record, as a percentage of the record. All Iranian figures are shown, together with 5 of the 16 Lebanese totals; all are plotted in Figure 3. HRANA: Human Rights Activists News Agency.*

![**Figure 3. Counted short.** The real-time record (line, cumulative) beside death totals reported by named institutions (open markers), for (A) all Iranian deaths, (B) Iranian civilians and (C) Lebanon. Days 1–40 are shaded.](../output/figures/fig3_counted_short.png){width=100%}

**What lies outside the record.** Indirect deaths are not in the record, and nothing in these data can measure them. Table 4 shows the scale they could reach under published ratios. Applied to the 3,166 Iranian deaths in the record, a ratio of 0.5:1 implies 1,583 indirect deaths; 3:1 implies 9,498; 4:1 implies 12,664, for a total of 15,830; and 15:1 implies 47,490. These are scenarios, not estimates.

**Table 4. Scenarios: indirect deaths implied by published indirect-to-direct ratios.**

| Indirect : direct ratio | Where the ratio comes from | Iran: indirect deaths implied | Iran: total implied | Lebanon: indirect deaths implied | Lebanon: total implied |
|----------|----------------------------------|---------:|---------:|---------:|---------:|
| 0.5 : 1 | Iraq 2003–2011 national household survey: more than 60% of excess deaths were violent (Hagopian et al. 2013) | 1,583 | 4,749 | 1,496 | 4,490 |
| 3 : 1 | Low end of the range seen in most conflicts since the 1990s (Geneva Declaration Secretariat 2008) | 9,498 | 12,664 | 8,979 | 11,972 |
| 4 : 1 | 'Reasonable average' for contemporary conflicts (Geneva Declaration Secretariat 2008) | 12,664 | 15,830 | 11,972 | 14,965 |
| 15 : 1 | High end of that range (Geneva Declaration Secretariat 2008) | 47,490 | 50,656 | 44,895 | 47,888 |

*Indirect deaths = ratio × direct deaths in the real-time record (3,166 Iranian; 2,993 Lebanese). Total = direct + indirect. No row is a measurement; the ratio for this war can be established only by a post-war mortality survey.*

# Discussion

## Principal findings

The three findings describe one process. Most of the recorded killing in the first 170 days of the 2026 US–Iran war happened in its first 40 days: four in five deaths overall, and 98.7% of Iranian deaths. Damage to Iran's health system was reported over the same weeks, so the system met its largest surge of casualties while it was itself under attack. In Lebanon, where the killing continued after Day 40, so did attacks on health care and the killing of health workers. Harm to water, power and medical supply continued after the killing in Iran had largely stopped. The real-time record that measures all of this is built from deaths reported on the day of a strike. It therefore cannot contain the deaths that follow, later, from the damage. Its civilian category sits below every institutional civilian count, and in Lebanon running totals rose well above it.

Taken together: **the war killed early, it left the systems people survive on damaged, and the count that results is short.**

## Interpretation and comparison with other work

*Timing.* The concentration of deaths in the opening weeks is consistent with an air campaign that struck a population which had not yet sheltered or fled, against a target set that was still intact. The difference between Iran and Lebanon shows that the phase boundaries were political: the ceasefire with Iran held as far as the record of Iranian deaths is concerned, while the fighting in Lebanon went on.

*Health-system harm.* A mass-casualty surge is met with the staff, blood, beds and power available at that moment [7]. In Iran, the reported damage to hospitals and the largest wave of casualties fell in the same weeks, leaving no time to reinforce or resupply between them. The damage did not end when the killing did. The latest inventory lists 309 damaged facilities and seven evacuated hospitals, and attacks on water supplies continued into July. This is the setting in which indirect deaths accumulate "long after the shooting stops" [3].

*Counting.* That the record falls short is not a defect peculiar to this dataset. Real-time death records are assembled mostly from reports of deaths attributed to violence at the time it occurs [4]. They will always miss later deaths, which household mortality surveys find only years afterwards [6]. This dataset makes the shortfall visible because it keeps the real-time record and the later institutional totals side by side. The Lebanese pattern, agreement at first and a widening gap afterwards, is what one would expect when one series adds deaths confirmed later and the other does not. The Iranian pattern, a several-fold spread between sources within two days, reflects a reporting environment of internet blackouts and competing claims, which the dataset documents [10].

*Scale of what is missing.* The published range of indirect-to-direct ratios is wide [5, 6], and Iran differs from the low-income settings that dominate that range: it entered the war with a well-developed health system and infrastructure. The Geneva Declaration Secretariat attributed Iraq's comparatively low ratio partly to intense violence and relatively well-developed infrastructure [5], and the Iraq national survey found most excess deaths to be violent [6]. The lower scenarios in Table 4 may therefore be the more plausible for Iran. Even so, the 0.5:1 scenario implies 1,583 deaths outside the record. A 4:1 ratio, the figure behind widely reported estimates elsewhere [9], would imply a total of 15,830. We present these figures as a range so that no single number is quoted as an estimate.

## Implications

1. **Protection has to come early.** In this war, four in five recorded deaths had occurred by Day 40. Measures meant to protect civilians, such as ceasefire diplomacy, restrictions on targets near hospitals, and pre-positioned medical supplies, achieve most when they arrive in the first weeks.
2. **Protecting health care and water protects lives during the war and after it.** Damage to hospitals, power and water reduces the capacity to treat the injured now and creates the conditions for indirect deaths later. Damage to water and power infrastructure should be treated as an early warning of indirect deaths.
3. **Report tolls as floors, with source and date.** A figure such as "3,166 Iranians killed" should be published as a floor, together with the institution that reported it and its date. The civilian category of the real-time record should not be quoted as the civilian toll.

## Strengths and limitations

The study's strengths are its simplicity and its transparency. It uses an open, frozen dataset; five stated processing decisions; no modelling beyond a difference in means; and items each traceable to a quoted dataset record. Every number is regenerated from the data by one command.

It also has limitations. (1) The real-time record is a compilation of released reports, not a death registry; its daily values are estimates, many of them rounded, and the dataset rates them as of medium confidence. (2) Its split between Iranian civilian and military deaths differs sharply from institutional counts, which is why our main analyses use total deaths. (3) The death totals and health-system reports come in part from parties to the conflict, use different definitions, and are shown unreconciled; some health-system reports are claims that could not be verified. (4) The health-system record lists reported harm, not a census, and is drawn from one class of records; harms recorded only elsewhere in the dataset are not included. (5) Strike days are defined for strikes on Iran only, because the dataset has no coded strike file for Lebanon. (6) The design is ecological and descriptive; it shows when things happened, not why. (7) The indirect-death scenarios rely on ratios imported from other wars and can be tested only by a post-war mortality survey.

# Conclusions

In the first 170 days of the 2026 US–Iran war, most of the recorded killing happened in six weeks, and those were the same six weeks in which Iran's health system was damaged. The record that measures the war counts deaths on the day of a strike, so it cannot see the deaths that follow from that damage. The deaths that can be counted are not the whole toll, and every count from this war should be reported as a floor, with its source and its date. A post-war mortality survey is the only way to learn the rest.

# Declarations

**Ethics approval and consent to participate.** Not applicable: the study uses publicly released, aggregate records and no individual-level data.

**Consent for publication.** Not applicable.

**Availability of data and materials.** The IranWar.ai Event-Level Research Dataset v1.2, the analysis code and all derived files are openly available at github.com/jethomasphd/WarTheater (`ResearchData/releases/v1.2/` and `ResearchData/Paper2/`).

**Competing interests.** [To be confirmed by the authors at submission.]

**Funding.** [To be confirmed by the authors at submission.]

**Authors' contributions.** EOM conceived the three-finding framing, drafted the clinical interpretation and wrote the first draft. JET designed the analysis, built the dataset and the reproducible pipeline, and revised the manuscript. Both authors read and approved the final manuscript. [Authors to confirm.]

**Acknowledgements.** We thank the IranWar.ai dataset contributors, A. Alpysbekova, N. Masara and P. Sharma.

# References

1. Murray CJL, King G, Lopez AD, Tomijima N, Krug EG. Armed conflict as a public health problem. BMJ. 2002;324(7333):346–349.
2. Guha-Sapir D, van Panhuis WG. Conflict-related mortality: an analysis of 37 datasets. Disasters. 2004;28(4):418–428.
3. Ghobarah HA, Huth P, Russett B. Civil wars kill and maim people—long after the shooting stops. Am Polit Sci Rev. 2003;97(2):189–202.
4. Checchi F, Roberts L. Documenting mortality in crises: what keeps us from doing better? PLoS Med. 2008;5(7):e146.
5. Geneva Declaration Secretariat. Global Burden of Armed Violence. Geneva: Geneva Declaration Secretariat; 2008. Chapter 2, The many victims of war: indirect conflict deaths.
6. Hagopian A, Flaxman AD, Takaro TK, Esa Al Shatari SA, Rajaratnam J, Becker S, et al. Mortality in Iraq associated with the 2003–2011 war and occupation: findings from a national cluster sample survey by the University Collaborative Iraq Mortality Study. PLoS Med. 2013;10(10):e1001533.
7. Kruk ME, Myers M, Varpilah ST, Dahn BT. What is a resilient health system? Lessons from Ebola. Lancet. 2015;385(9980):1910–1912.
8. World Health Organization. Surveillance System for Attacks on Health Care (SSA). Geneva: World Health Organization.
9. Khatib R, McKee M, Yusuf S. Counting the dead in Gaza: difficult but essential. Lancet. 2024;404(10449):237–238.
10. Thomas JE, Alpysbekova A, Osei Mensah E, Masara N, Sharma P. IranWar.ai: an open-source event-level dataset of the 2026 US–Iran conflict. Preprint; 2026. github.com/jethomasphd/WarTheater.
11. IranWar.ai Event-Level Research Dataset, release v1.2 (Days 0–170). 2026. github.com/jethomasphd/WarTheater, ResearchData/releases/v1.2.
12. IranWar.ai Research Agenda, Paper 1. Reciprocity without a lag: contemporaneous coupling and regime-contingent escalation in the 2026 US–Iran war. Working paper; 2026. github.com/jethomasphd/WarTheater, ResearchData/Paper1.
13. Newey WK, West KD. A simple, positive semi-definite, heteroskedasticity and autocorrelation consistent covariance matrix. Econometrica. 1987;55(3):703–708.

<!-- GENERATED FILE — do not edit. Edit paper2_manuscript.template.md and run `bash run_all.sh`. -->

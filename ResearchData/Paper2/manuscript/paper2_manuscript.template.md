---
title: "Killed Early, Left Damaged, Counted Short: Deaths, Hospitals and the Limits of Real-Time Counting in the 2026 US–Iran War"
---

**Eugene Osei Mensah, BSN, RN**^1^ · **Prakhar Sharma, PhD**^1^ · **Aigerim Alpysbekova, MPH, PhD(c)**^1^ · **Jacob E. Thomas, MA, PhD**^1,\*^

^1^ IranWar.ai Working Group. ^\*^ Senior and corresponding author; correspondence via github.com/jethomasphd/WarTheater.

IranWar.ai Working Paper No. 2 · December 2026 · Preprint, not peer reviewed

# Abstract

**Background.** Wars kill in two ways: directly, through violence, and later, through damage to the hospitals, water and power that keep people alive. The first death tolls the world sees are now compiled within hours from open sources, increasingly by artificial intelligence (AI), and they count only the first kind. We asked what one such real-time record of the 2026 US–Iran war shows about when people died and when health care was hit, and what it cannot show.

**Methods.** We analysed the first 170 days (28 February–16 August 2026) of the IranWar.ai dataset, a daily open-source record built by AI agents under human review. We used its daily deaths, its reports of harm to health care and water, and its record of strike days.

**Results.** Of {{total_deaths}} recorded deaths, {{early_share_deaths}} occurred in the first 40 days, including {{iran_early_share}} of Iran's. Iran's health system was hit in the same weeks: {{iran_fac_d39}} of {{iran_fac_final}} damaged health facilities had been reported by Day 39. Of Iran's recorded deaths, {{iran_on_strike_share}} fell on days with a recorded strike; across an {{cf_days}}-day ceasefire the record holds {{cf_iran}}.

**Conclusions.** Most of the killing came early, while hospitals were being damaged. The record counts people killed on the day of a strike, so it cannot see those who die later because care, water and power were lost. Official counts published since then differ from it and have been revised both up and down. Every toll from this war is a floor.

**Keywords:** armed conflict; attacks on health care; hospitals; mortality; open-source intelligence; artificial intelligence; information integrity; Iran; Lebanon.

**JEL classification:** F51; H56; I18; D83.

**Suggested citation:** Osei Mensah E, Sharma P, Alpysbekova A, Thomas JE. Killed early, left damaged, counted short: deaths, hospitals and the limits of real-time counting in the 2026 US–Iran war. IranWar.ai Working Paper No. 2; December 2026.

**Data and code:** github.com/jethomasphd/WarTheater, `ResearchData/Paper2/` (one command reproduces every number, table and figure).

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# The finding in brief

**Most of the killing came in six weeks, at the same time Iran's hospitals were being hit, and the real-time count cannot see the deaths that follow.**

- **Killed early.** Four in five recorded deaths came in the first 40 days of the war; for Iran, 99%. The window to protect civilians was weeks, not months.
- **Left damaged.** Health facilities were damaged in those same weeks. A damaged hospital goes on costing lives after the bombing stops, through untreated wounds and illness, lost power and unsafe water.
- **Counted short.** The record counts people killed on the day of a strike, so those later deaths never enter it. Official counts move after the fact as well. Every war toll is a floor, and only a frozen, sourced and dated record shows how it changed.

# 1. Introduction

Every war has two death tolls. The first is the people killed by bombs, missiles and gunfire. The second is the people who die later, because the hospital that would have treated them, the water plant that supplied them or the power that ran their dialysis machine was destroyed. The first toll is counted, usually within days. The second almost never is.

**Why this paper looks at health facilities.** Hospitals, clinics and ambulances, and the water and power they run on, are the link between the two tolls. Whether a wounded person survives depends on reaching a working hospital, with staff, blood, power and an operating theatre. Whether a person with diabetes, kidney failure, an infection or a difficult birth survives a war also depends on care that keeps running. When health facilities are damaged, both tolls rise. More of the wounded die, and ordinary illness becomes deadly. This is why the laws of war give medical facilities special protection [1, 2]. It is also why their condition is an early warning of the deaths that a count will miss. Tracking when health care is hit, set beside when people die, shows how much of a war's toll the counting can see.

The first numbers the public sees about a war are now assembled within hours from news reports, official statements and humanitarian agencies. More and more often, AI systems do the assembling. The IranWar.ai dataset is one such record. It has followed the 2026 US–Iran war every day since the first strikes on 28 February 2026. AI agents draft each day's update from named sources, a person reviews it, and every entry keeps its source [3].

We asked three questions of the record's first 170 days. When did people die? When was health care hit? And what kind of death can a real-time record count?

# 2. Methods

We used the frozen release (v1.2) of the IranWar.ai dataset, covering Days 1–170 (28 February–16 August 2026) [3]. We took three things from it, exactly as recorded:

- **Daily deaths:** the number of deaths recorded each day for Iran (civilian and military combined), Lebanon, and the US and Israeli militaries. We call this the **real-time record**.
- **Harm to health care:** every report of damage or attack affecting hospitals, clinics, ambulances, health workers, medical supplies, or the water and power that health care and communities depend on. These come from the dataset's {{n_records_read}} humanitarian and infrastructure records: {{n_health_items}} reports, each copied word for word and dated to the day it describes (all are listed in Supplementary Table S1).
- **Strike days:** days on which the dataset's coded list of US and Israeli strikes on Iran shows at least one strike ({{n_strike_days}} of 170 days).

We report counts and percentages. For one comparison, deaths per day in the first 40 days against the rest, we give a 95% confidence interval: the range in which the true difference plausibly lies. The interval uses a standard adjustment for the fact that a deadly day tends to follow a deadly day [4]. One command rebuilds every number, table and figure from the frozen data. The study uses only public, aggregate records and no information about individuals.

# 3. Results

## 3.1 Killed early

The record holds {{total_deaths}} deaths. {{early_share_deaths}} of them came in the first 40 days, which were {{early_share_days}} of the period (Table 1; Figure 1). Deaths averaged {{all_mean_early}} a day in the first 40 days and {{all_mean_later}} a day afterwards, a difference of {{all_diff}} (95% confidence interval {{all_ci}}). For Iran, {{iran_early_share}} of recorded deaths came in the first 40 days. Lebanon was different: the fighting there went on, and {{lebanon_after}} more Lebanese deaths were recorded after Day 40.

**Table 1. Deaths in the real-time record: the first 40 days against the remaining 130.**

{{TABLE:table1_first40_vs_rest}}

## 3.2 Left damaged

Health care was hit on the same clock as the killing (Figure 1). In Iran, {{hosp_d15}} hospitals had been reported damaged by Day 15, and {{iran_fac_d39}} health facilities by Day 39. The latest figure in the dataset is {{iran_fac_final}}, so {{iran_fac_share_d39}} of the reported damage came within the first 40 days, the same weeks in which most of the killing happened. In Lebanon, where the killing went on, so did the killing of health workers: more than {{lb_hw_0}} by Day {{lb_hw_day0}}, and {{lb_hw_1}} by Day {{lb_hw_day1}}. Harm to water outlasted the main fighting. On Day 140 a desalination plant in southern Iran was destroyed, leaving about {{bonji_people}} people without drinking water.

![**Figure 1. When people died, and when health care was hit.** Deaths recorded each day in Iran and Lebanon. The first 40 days are shaded. Boxes mark reports of harm to health care or water, placed on the day they describe.](../output/figures/fig1_deaths_and_health_harm.png){width=100%}

## 3.3 Counted short

Only {{share_strike_days}} of days had a recorded strike on Iran, yet those days hold {{iran_on_strike_share}} of Iran's recorded deaths (Figure 2). When the strikes paused, the count stopped: across the {{cf_days}}-day ceasefire the record holds {{cf_iran}} Iranian deaths. The record counts people killed by a strike, on the day of the strike. A patient who dies after missing dialysis, a mother who dies giving birth without a skilled attendant, a child who dies from unsafe water: none of them can appear in it. These are exactly the deaths that damaged health care produces.

![**Figure 2. The count only moves when bombs fall.** Share of the 170 days with a recorded strike on Iran, and share of Iran's recorded deaths that fell on those days.](../output/figures/fig2_counted_on_strike_days.png){width=100%}

# 4. Discussion

## 4.1 What this means

Three lessons follow, one from each finding.

**Protect early.** Most of the killing in this war came in its first six weeks. Ceasefires, limits on strikes near hospitals and emergency medical supplies do the most good at the start. Protection that arrives late arrives too late.

**Protect health care, because it is where the second toll begins.** Iran's hospitals were being damaged in the same weeks that most people were being killed, which is exactly when the wounded needed them most. A damaged hospital does not stop costing lives when the bombing stops. Every day it cannot operate, the wounded and the sick lose the care that would have kept them alive. International law already protects medical facilities for this reason [1, 2]. These data show when that protection failed in this war, and why the cost does not end with the bombing.

**Count honestly.** The real-time record cannot see those later deaths. Studies of earlier wars suggest how many there could be. Estimates range from fewer than one indirect death for each direct death, as in Iraq after 2003, to an often-quoted average of four [5–7]. For Iran that would mean between {{sc_low}} and {{sc_avg}} deaths that no count yet includes. Only a household survey after the war can say for certain [8]. Until then, every toll from this war should be reported as a floor.

## 4.2 The count keeps moving

Official figures published since the record closed tell a second story (Table 2). Nine months after the war began, we could find no final death toll from Iran's government. Two of its own agencies gave different totals within a week of each other [P1]. A monitoring group counted {{ext_civ_ratio}} times as many Iranian civilians as the real-time record [P1], and the record itself contains the reason. It notes that a single strike on a girls' school on Day 1 killed {{minab_killed}} people, yet lists {{minab_day1_civ}} Iranian civilian deaths for that day. Lebanon's health ministry, which keeps adding deaths as bodies are recovered, reported {{ext_leb_diff}} more deaths than the record [P2].

**Table 2. The real-time record beside figures published later.**

{{TABLE:table2_record_vs_published}}

*Note. Published figures were found online and checked on 2 December 2026 (sources P1–P8 in the References).*

Official counts also move. In April, the World Health Organization removed attacks on Iranian health care that a software glitch had entered twice [P4]. That revision was a correction. In July, the Pentagon's public count of US military deaths fell overnight from 18 to 14, and the department blamed "temporary data disruptions" (Figure 3) [P5]. In September, the Washington Post reported that internal figures were higher [P6]. The Defense Secretary called the report "a complete lie" [P7], and within weeks the public count rose to 21 and then 23 [P7, P8]. Some revisions correct the record. Others may manage it. The numbers alone cannot tell us which. A frozen, dated record can at least show that a number changed, when, and in which direction.

![**Figure 3. The official count moves.** US military deaths in the Pentagon's public casualty database, as published on each date. Dots are published values; dotted lines only join them. Sources P5–P8.](../output/figures/fig3_official_count_moves.png){width=100%}

## 4.3 The information flood: what comes next

The first IranWar.ai paper warned of an information flood with two layers [3]. The first layer is that information now arrives faster than anyone can check it. The second is that powerful actors exploit that speed on purpose. That paper urged readers to treat disagreements between sources "as political facts before reading them as errors." The death counts of this war show both layers at work. We see four things coming.

**1. The first count will be written by machines.** In the next war, AI agents will compile death tolls from open sources within hours of the first strike, as they did here. Most readers will not know a machine wrote what they are reading. That first number will become the anchor every later figure is measured against.

**2. History will be revised quietly.** Official counts will arrive later, and they will move. Some revisions will correct honest errors; some will serve someone's interest. Once attention has moved on, a changed number simply replaces the old one, and the change leaves no trace unless someone kept the original.

**3. Machines will learn from machines.** AI summaries of daily records will become the training data for the next AI systems. Each step strips away the source and the doubt, until a rough estimate from the first week of a war is repeated years later as fact [3, 9].

**4. The uncounted will disappear.** Records built from strikes will count the people killed by strikes. Those who die later from broken hospitals and unsafe water will vanish from memory unless someone holds the record open.

The defence is not a better number. It is a record that remembers: frozen at regular intervals, dated, linked to its sources, and kept beside the counts that disagree with it. Anyone, person or machine, should be able to ask where a number came from and how it changed. In the wars to come, the hardest question will not be how many died. It will be who counted, when, and whether anyone kept the first count.

## 4.4 Limitations

The real-time record is built from released reports, not a register of deaths. Its daily figures are estimates, and its labels of who was a civilian should not be relied on. The reports of harm to health care are reports, not a census, and some come from parties to the war. The study shows when things happened, not why. The published figures in Table 2 may change after our check.

# 5. Conclusion

In the first 170 days of the 2026 US–Iran war, most of the killing came in six weeks, while Iran's hospitals were being damaged. The real-time record counts people killed on the day of a strike. It cannot see the people that damaged health care kills later, and the official counts that followed have moved up and down. Every toll from this war is a floor. Every count should carry its source and its date, and the first count should be kept.

# Declarations

**Ethics.** Not applicable: public, aggregate records only; no individual-level data.

**Data and code.** The dataset (release v1.2), analysis code and all derived files are openly available at github.com/jethomasphd/WarTheater (`ResearchData/releases/v1.2/`, `ResearchData/Paper2/`). Published figures are listed with web addresses in `ResearchData/Paper2/data/external_figures.csv`.

**Use of AI.** The IranWar.ai dataset is compiled by AI research agents (Anthropic Claude) under human review [3]. AI tools also assisted with the analysis code and with drafting and editing this paper. The authors are responsible for the content.

**Author contributions.** EOM conceived the three-finding framing, led the clinical interpretation and wrote the first draft. PS and AA contributed to the IranWar.ai dataset, the interpretation of the findings and the critical revision of the manuscript. JET conceived and leads IranWar.ai, designed the analysis and the reproducible pipeline, and supervised the work. All authors approved the final version. [Authors to confirm.]

**Funding and competing interests.** [To be confirmed by the authors before posting.]

**Acknowledgements.** We thank everyone who has contributed to the IranWar.ai dataset.

# References

1. Geneva Convention (IV) relative to the Protection of Civilian Persons in Time of War. Geneva, 12 August 1949. Article 18 (protection of civilian hospitals).
2. United Nations Security Council. Resolution 2286 (2016), condemning attacks on medical facilities and personnel in armed conflict. S/RES/2286 (2016); adopted 3 May 2016.
3. Thomas JE, Alpysbekova A, Osei Mensah E, Masara N, Sharma P. IranWar.ai: an open-source event-level dataset of the 2026 US–Iran conflict. Preprint; 13 May 2026. github.com/jethomasphd/WarTheater.
4. Newey WK, West KD. A simple, positive semi-definite, heteroskedasticity and autocorrelation consistent covariance matrix. Econometrica. 1987;55(3):703–708.
5. Geneva Declaration Secretariat. Global Burden of Armed Violence. Geneva: Geneva Declaration Secretariat; 2008. Chapter 2.
6. Hagopian A, Flaxman AD, Takaro TK, Esa Al Shatari SA, Rajaratnam J, Becker S, et al. Mortality in Iraq associated with the 2003–2011 war and occupation: findings from a national cluster sample survey by the University Collaborative Iraq Mortality Study. PLoS Med. 2013;10(10):e1001533.
7. Khatib R, McKee M, Yusuf S. Counting the dead in Gaza: difficult but essential. Lancet. 2024;404(10449):237–238.
8. Checchi F, Roberts L. Documenting mortality in crises: what keeps us from doing better? PLoS Med. 2008;5(7):e146.
9. Shumailov I, Shumaylov Z, Zhao Y, Papernot N, Anderson R, Gal Y. AI models collapse when trained on recursively generated data. Nature. 2024;631(8022):755–759.

**Published sources** (checked 2 December 2026)

- P1. Agence France-Presse. Iran reports 3,468 dead in war with US, Israel: official. Arab News, 18 April 2026. arabnews.com/node/2640414/middle-east
- P2. Israeli strikes push up Lebanon's death toll, deepen economic strain. CGTN, 22 August 2026. news.cgtn.com
- P3. Lebanon says death toll from Israeli aggression rises to 8,957. SANA, 6 November 2026. sana.sy/en/middle-east/2356453
- P4. World Health Organization, Regional Office for the Eastern Mediterranean. Middle East situation report 4, 2 April 2026. emro.who.int
- P5. Pentagon lowers count of Iran war dead and wounded, sparking questions. ABC News / Good Morning America, 25 July 2026. goodmorningamerica.com
- P6. Robertson N, Copp T, Strobel WP, Horton A. More U.S. troops have died amid Iran war than Pentagon has disclosed publicly. The Washington Post, 18 September 2026.
- P7. Copp T, Robertson N, Horton A, Strobel WP. Pentagon raises official toll of troops who died during war with Iran to 21. The Washington Post, 10 October 2026.
- P8. Pentagon Iran war troop deaths. Stars and Stripes, 29 October 2026. stripes.com

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# Supplementary Table S1

**Table S1. Every report of harm to health care, water, power and medical supply in the dataset's humanitarian and infrastructure records.**

{{TABLE:tableS1_health_system_record}}

*Note. Record: the dataset entry each row is copied from; the analysis checks the quoted text on every run. Reports are shown as recorded, with the source the entry names. Some are unverified claims. Items dated ≤170 come from end-of-period inventories that do not state when they were compiled.*

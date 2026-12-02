# Paper 2 — Killed Early, Left Damaged, Counted Short

**Deaths, hospitals and the limits of real-time counting in the 2026 US–Iran war.**
Eugene Osei Mensah, BSN, RN · Prakhar Sharma, PhD · Aigerim Alpysbekova, MPH, PhD(c) ·
Jacob E. Thomas, MA, PhD (senior author) · IranWar.ai Working Group · Working Paper No. 2

**Formatted for SSRN.** Upload `manuscript/paper2_manuscript.pdf`. The form fields (title,
authors, abstract, keywords, JEL codes) are ready to paste from `docs/SSRN_FORM.md`.

> In the first 170 days of the war, most of the recorded killing happened in six
> weeks. Those were the same six weeks in which Iran's health system was damaged.
> The record that measures the war counts deaths on the day of a strike, so it
> cannot see the deaths that follow from that damage. Every toll from this war is
> a floor.

| | Finding | The evidence, in one line |
|---|---|---|
| 1 | **Killed early** | Days 1–40 were 23.5% of the period and held 79.6% of the 6,213 recorded deaths, including 98.7% of Iran's. Lebanon was the exception: 1,212 Lebanese deaths came after Day 40. |
| 2 | **Left damaged** | Of the 309 damaged Iranian health facilities in the latest Iranian Red Crescent figure, 307 (99.4%) had been reported by Day 39. In Lebanon, the health ministry's count of health workers killed rose from more than 100 (Day 49) to 127 (Day 93). Water and supply harm continued into July. |
| 3 | **Counted short** | 98.1% of Iranian deaths in the real-time record fall on the 40% of days with a recorded strike. Across the 89-day ceasefire the record holds 3 Iranian deaths, so deaths caused later by the damage cannot appear in it. |

**Structure.** Introduction, Methods and Results use IranWar.ai data only. The Discussion
sets the real-time record beside official figures published since then (Table 2, all
sourced online and listed in `data/external_figures.csv`). It covers revisions made
for accuracy and revisions that are harder to read (Figure 3: the Pentagon's public count
of US military deaths, 18 → 14 → 18 → 21 → 23). It closes with **"The information flood:
what comes next"**, four forecasts about AI-written first counts and quiet revision,
built on the first IranWar.ai paper. A short read: about 1,400 words of main text.

**Read the paper:** [`manuscript/paper2_manuscript.md`](manuscript/paper2_manuscript.md)
(Word version: `manuscript/paper2_manuscript.docx`).
**Journalists:** start with [`docs/PRESS_BRIEF.md`](docs/PRESS_BRIEF.md). It gives
the numbers that are safe to quote and the wording to use.

## Reproduce everything (one command, about 30 seconds)

```bash
cd ResearchData/Paper2
python3 -m pip install -r requirements.txt   # plus pandoc 3.x for the .docx
bash run_all.sh
```

The pipeline reads the frozen release `../releases/v1.2/iranwar_event_dataset.csv`
and refuses to run if its checksum differs. It rebuilds the data files, the tables,
the 3 figures and the manuscript itself. Every number in the paper is inserted
from the analysis outputs, never typed by hand. There is no randomness and no
network access, and two runs produce byte-identical files.

## The data, in five decisions

The dataset is the source of truth. It was compiled in real time, with deaths
entered as they were released, some on the day and some later. The paper analyses
that record as it stands and compares it with the later totals published by named
institutions, which are also in the dataset. It never adjusts one to match the other.

1. **Release:** frozen v1.2, Days 1–170 (28 Feb – 16 Aug 2026).
2. **Deaths:** the 850 daily death records (5 groups × 170 days), used as recorded.
   Iranian deaths = civilian + military.
3. **Strike days:** days on which the coded strike file records a US or Israeli strike
   location in Iran (68 days).
4. **Phases:** Paper 1's four phases (Days 1–40, 41–129, 130–152, 153–170).
5. **Death totals and the health-system record:** from the dataset's 65 humanitarian and
   infrastructure-damage records, every death total attributed to a named institution
   (33) and every report of harm to health care, water, power or medical supply (26),
   copied verbatim. Each is checked against its event ID and quoted text on every run.

Reasons for each decision are in [`docs/METHODS.md`](docs/METHODS.md).

## What's here

```
Paper2/
├── README.md                    this file
├── run_all.sh                   one-command rebuild
├── requirements.txt             pinned Python dependencies
├── src/
│   ├── common.py                constants, the 5 decisions, the one statistical tool, figure style
│   ├── records.py               the 60 items copied from the dataset (event id + verbatim quote)
│   ├── 00_build_data.py         dataset -> data/daily.csv, data/institutional_figures.csv
│   ├── 01_finding1_timing.py    Finding 1 -> Table 1, Figure 1
│   ├── 02_finding2_health_system.py   Finding 2 -> Table 2, Figure 2
│   ├── 03_finding3_counted_short.py   Finding 3 -> Tables 3–4, Figure 3
│   ├── 04_build_manuscript.py   numbers + tables + template -> manuscript (.md, .docx)
│   ├── make_reference_docx.py   Word style sheet
│   └── polish_docx.py           journal-style tables, page numbers, reproducible .docx
├── data/
│   ├── daily.csv                170 days x 12 columns
│   ├── institutional_figures.csv  the same 60 items, verified
│   └── external_figures.csv     later official figures used in the Discussion (URL + access date)
├── output/
│   ├── tables/                  table1, table2 (Discussion), tableS1 (supplement) (.csv)
│   ├── figures/                 fig1–fig3 (.png 300 dpi + vector .pdf)
│   └── numbers/                 every number quoted in the paper, as exact strings (.json)
├── manuscript/
│   ├── paper2_manuscript.template.md   the prose (edit this)
│   ├── paper2_manuscript.md            generated paper
│   └── paper2_manuscript.docx          generated Word manuscript
├── docs/
│   ├── METHODS.md               every decision and why; sources for the ratios
│   ├── CODEBOOK.md              every column of every file
│   ├── PRESS_BRIEF.md           for journalists: safe numbers, safe wording
│   ├── REVISION_NOTES.md        what changed in each revision, and why
│   ├── SSRN_FORM.md             generated: SSRN form fields to paste
│   └── SUBMISSION_CHECKLIST.md  items the authors must complete before submitting
└── archive/                     earlier versions (v1, v2, the v3 draft); see archive/README.md
```

**To edit the paper:** change `manuscript/paper2_manuscript.template.md`, then run
`bash run_all.sh`. Numbers go in as `{{key}}` placeholders (keys are listed in
`output/numbers/*.json`). The build fails if a placeholder has no computed value.

## Citation

Osei Mensah E, Sharma P, Alpysbekova A, Thomas JE. *Killed early, left damaged, counted
short: deaths, hospitals and the limits of real-time counting in the 2026 US–Iran war.*
IranWar.ai Working Paper No. 2; December 2026. github.com/jethomasphd/WarTheater,
ResearchData/Paper2.

Data: IranWar.ai Event-Level Research Dataset, release v1.2 (Days 0–170).

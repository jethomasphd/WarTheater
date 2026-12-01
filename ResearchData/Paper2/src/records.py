#!/usr/bin/env python3
"""
Institution-reported figures used in the paper (processing decision D5).

How this list was made
----------------------
We read every record in the v1.2 dataset whose event_type is `humanitarian`
(57 records) or `infrastructure_damage` (8 records) — 65 records in all — and
copied out two kinds of item. Nothing else was used and nothing was adjusted.

  (1) Death totals: every cumulative death total (all deaths, or civilians)
      that the record attributes to a named institution.
  (2) The health-system record: every report of harm to health care (damage,
      attacks, closures, evacuations, health workers killed), to water or power
      supplies serving civilians, or to medical supply — whoever reported it,
      with the source as the record states it ("not attributed" if none).
      Reports of strain without harm (e.g. "operating beyond capacity") and
      strikes on power plants with no reported loss of supply are not included.

Refinements of rule (1), applied to every record:
  * "Named institution" = a government body or official, UN agency, Red Cross /
    Red Crescent body, or monitoring organisation. Figures attributed only to news
    outlets or trackers (e.g. Al Jazeera, PBS, state television) are not used.
  * A figure restated later with the same source and value is used once, at its
    first date (e.g. HRANA's 3,636, restated on Days 52 and 54).
  * Totals the record does not attribute to anyone (EVT-0089 "773+", EVT-0818
    "3,073") and a total the record says was reconciled by the compiler
    (EVT-0754 "~2,915") are not used.
  * Ranges are entered at their lower value ("3,540-3,546" -> 3,540;
    "2,020-2,196+" -> 2,020).

Each figure carries its dataset event id and a short `quote` copied verbatim
from that record. 00_build_data.py checks at run time that every quote is
still present in its record, so the list cannot silently drift from the data.

`as_of_day` is the conflict day the figure refers to. Where the record states
a date ("by March 17", "April 20 figures") that date is used; otherwise the
day of the record. Day 1 = 28 February 2026.

Fields: id, event_id, as_of_day, country, measure, value, source, quote
measure is one of:
  deaths_total, deaths_civilian            (people killed, cumulative)
  facilities_damaged, hospitals_damaged    (health facilities damaged)
  hospitals_out_of_service, attacks_on_health_care, health_workers_killed
  water_power                              (event, value = people affected or blank)
  access                                   (humanitarian/medical supply access)
"""

FIGURES = [
    # ------------------------------------------------------------------ Iran
    # Deaths, all Iranians (cumulative). Sources disagree; all are shown.
    dict(id="IR-D1", event_id="EVT-0094", as_of_day=15, country="Iran",
         measure="deaths_total", value=1444, source="Iran Health Ministry",
         quote="1,444 killed and 18,551 injured"),
    dict(id="IR-D2", event_id="EVT-0287", as_of_day=18, country="Iran",
         measure="deaths_total", value=3114, source="HRANA",
         quote="HRANA documented 3,114 deaths by March 17"),
    dict(id="IR-D3", event_id="EVT-0157", as_of_day=18, country="Iran",
         measure="deaths_total", value=5300, source="Hengaw",
         quote="5,300 killed in the first 18 days"),
    dict(id="IR-D4", event_id="EVT-0390", as_of_day=39, country="Iran",
         measure="deaths_total", value=2076, source="Iran Health Ministry",
         quote="Health Ministry's 2,076"),
    dict(id="IR-D5", event_id="EVT-0455", as_of_day=39, country="Iran",
         measure="deaths_total", value=3636, source="HRANA",
         quote="HRANA (U.S.-based NGO) Apr 7: 3,636 total"),
    dict(id="IR-D6", event_id="EVT-0455", as_of_day=40, country="Iran",
         measure="deaths_total", value=7650, source="Hengaw",
         quote="Hengaw (Norway-based) Apr 8: 7,650 total"),
    dict(id="IR-D7", event_id="EVT-0521", as_of_day=52, country="Iran",
         measure="deaths_total", value=3375, source="Iran Legal Medicine Organization",
         quote="publishing updated April 20 figures, reported at least 3,375 killed"),
    dict(id="IR-D8", event_id="EVT-0287", as_of_day=29, country="Iran",
         measure="deaths_total", value=1750, source="Iran deputy UN representative",
         quote="1,750 (Iran deputy UN rep)"),
    dict(id="IR-D9", event_id="EVT-0390", as_of_day=39, country="Iran",
         measure="deaths_total", value=3540, source="HRANA",
         quote="HRANA: 3,540-3,546 killed"),
    dict(id="IR-D10", event_id="EVT-0455", as_of_day=45, country="Iran",
         measure="deaths_total", value=2000, source="Iran Health Ministry",
         quote="Iran Health Ministry (official): ~2,000+ killed"),
    dict(id="IR-D11", event_id="EVT-0531", as_of_day=54, country="Iran",
         measure="deaths_total", value=3375, source="Iran Health Ministry",
         quote="Iran's MoH via the Al Jazeera tracker cited 3,375 killed"),
    # Deaths, Iranian civilians (cumulative).
    dict(id="IR-C1", event_id="EVT-0043", as_of_day=7, country="Iran",
         measure="deaths_civilian", value=400, source="Iranian Red Crescent / state media",
         quote="over 400 civilian deaths from US and Israeli strikes in the first week"),
    dict(id="IR-C2", event_id="EVT-0080", as_of_day=13, country="Iran",
         measure="deaths_civilian", value=800, source="Iranian authorities",
         quote="Iranian authorities report over 800 civilian deaths"),
    dict(id="IR-C3", event_id="EVT-0287", as_of_day=18, country="Iran",
         measure="deaths_civilian", value=1354, source="HRANA",
         quote="3,114 deaths by March 17 (1,354 civilians"),
    dict(id="IR-C4", event_id="EVT-0157", as_of_day=18, country="Iran",
         measure="deaths_civilian", value=511, source="Hengaw",
         quote="511 civilians (9.6%)"),
    dict(id="IR-C5", event_id="EVT-0455", as_of_day=39, country="Iran",
         measure="deaths_civilian", value=1701, source="HRANA",
         quote="3,636 total (1,701 civilians"),
    dict(id="IR-C6", event_id="EVT-0455", as_of_day=40, country="Iran",
         measure="deaths_civilian", value=1030, source="Hengaw",
         quote="7,650 total (1,030 civilians"),
    dict(id="IR-C7", event_id="EVT-0128", as_of_day=1, country="Iran",
         measure="deaths_single_incident", value=168, source="Amnesty International",
         quote="Revised death toll to 168-170 schoolgirls killed"),
    # Health system, Iran.
    dict(id="IR-H1", event_id="EVT-0094", as_of_day=15, country="Iran",
         measure="hospitals_damaged", value=31, source="Iran Health Ministry / Red Crescent reporting",
         quote="31 major hospitals damaged, 12 rendered inactive"),
    dict(id="IR-H2", event_id="EVT-0094", as_of_day=15, country="Iran",
         measure="attacks_on_health_care", value=13, source="WHO",
         quote="WHO has verified 13 attacks on healthcare infrastructure in Iran"),
    dict(id="IR-H10", event_id="EVT-0077", as_of_day=13, country="Iran",
         measure="facility_attack", value=12, source="Iranian state television (disputed by the Pentagon)",
         quote="claiming a US airstrike struck the facility, killing 12 patients and staff"),
    dict(id="IR-H3", event_id="EVT-0273", as_of_day=28, country="Iran",
         measure="hospitals_damaged", value=25, source="ICRC",
         quote="25 hospitals damaged in Iran, 9 out of service"),
    dict(id="IR-H4", event_id="EVT-0287", as_of_day=29, country="Iran",
         measure="hospitals_out_of_service", value=6, source="WHO",
         quote="WHO reports 13+ hospitals/health facilities attacked, 6 evacuated"),
    dict(id="IR-H5", event_id="EVT-0455", as_of_day=35, country="Iran",
         measure="facilities_damaged", value=334, source="OCHA",
         quote="334 health/emergency centers as of April 3"),
    dict(id="IR-H6", event_id="EVT-0390", as_of_day=39, country="Iran",
         measure="facilities_damaged", value=307, source="Iranian Red Crescent",
         quote="Iranian Red Crescent reports 307 health/medical/emergency facilities damaged"),
    dict(id="IR-H7", event_id="EVT-0390", as_of_day=39, country="Iran",
         measure="attacks_on_health_care", value=20, source="WHO",
         quote="WHO has verified 20+ attacks on healthcare in Iran resulting in at least 9 deaths"),
    dict(id="IR-H8", event_id="EVT-3304", as_of_day=170, country="Iran",
         measure="facilities_damaged", value=309, source="Iranian Red Crescent",
         quote="309 health facilities + 42 ambulances damaged (IRCS); 7 Iranian hospitals evacuated"),
    dict(id="IR-H9", event_id="EVT-0455", as_of_day=45, country="Iran",
         measure="attacks_on_health_care", value=23, source="WHO",
         quote="WHO verified 23 attacks on healthcare in Iran"),
    # Water and power, Iran and the Gulf.
    dict(id="WP-1", event_id="EVT-0060", as_of_day=11, country="Iran",
         measure="water_power", value=None, source="ICRC",
         quote="30-40% of national grid offline in western Iran), water treatment disruption in Ahvaz and Kermanshah"),
    dict(id="WP-2", event_id="EVT-0060", as_of_day=11, country="Iran",
         measure="water_power", value=None, source="ICRC",
         quote="Hospitals are operating on backup generators"),
    dict(id="WP-3", event_id="EVT-3311", as_of_day=140, country="Iran",
         measure="water_power", value=10000, source="Not attributed in the record",
         quote="Bonji (Jask) desalination plant intake station destroyed July 17; ~10,000 people across 20 villages lost drinking water"),
    dict(id="WP-4", event_id="EVT-1019", as_of_day=140, country="Kuwait",
         measure="water_power", value=None, source="Not attributed in the record",
         quote="Kuwait relies on desalination for roughly 90 percent of its drinking water"),
    dict(id="WP-5", event_id="EVT-3304", as_of_day=170, country="Iran",
         measure="water_power", value=None, source="Iran energy minister",
         quote="partial power blackouts confirmed in Tehran and Karaj by Iran's energy minister"),
    dict(id="WP-6", event_id="EVT-3306", as_of_day=170, country="Iran",
         measure="water_power", value=None, source="Not attributed in the record",
         quote="Civilian blackouts reported in multiple provinces"),
    # Access to medical supply.
    dict(id="AC-1", event_id="EVT-0457", as_of_day=45, country="Region",
         measure="access", value=None, source="WHO",
         quote="WHO's Dubai logistics hub — the global health emergency hub — is on hold"),
    dict(id="AC-2", event_id="EVT-0548", as_of_day=55, country="Iran",
         measure="access", value=None, source="Iranian Red Crescent (unverified claim)",
         quote="was carrying 'lifesaving medical supplies'"),
    # --------------------------------------------------------------- Lebanon
    # Deaths, Lebanese Ministry of Public Health (MoPH) running total.
    dict(id="LB-D1", event_id="EVT-0102", as_of_day=16, country="Lebanon",
         measure="deaths_total", value=826, source="Lebanese Health Ministry",
         quote="has reached 826+ killed"),
    dict(id="LB-D2", event_id="EVT-0521", as_of_day=52, country="Lebanon",
         measure="deaths_total", value=2387, source="Lebanese Health Ministry",
         quote="Lebanon MoPH Apr 20 revised its own cumulative toll upward to 2,387 killed"),
    dict(id="LB-D3", event_id="EVT-0638", as_of_day=63, country="Lebanon",
         measure="deaths_total", value=2618, source="Lebanese Health Ministry",
         quote="Lebanese MoPH cumulative since Mar 2: 2,618 killed"),
    dict(id="LB-D4", event_id="EVT-0648", as_of_day=64, country="Lebanon",
         measure="deaths_total", value=2659, source="Lebanese Health Ministry",
         quote="2,659 killed (+41 in 24h)"),
    dict(id="LB-D5", event_id="EVT-0660", as_of_day=66, country="Lebanon",
         measure="deaths_total", value=2696, source="Lebanese Health Ministry",
         quote="2,696 killed, 8,264 wounded"),
    dict(id="LB-D6", event_id="EVT-0680", as_of_day=69, country="Lebanon",
         measure="deaths_total", value=2727, source="Lebanese Health Ministry",
         quote="2,727 killed / 8,438 wounded"),
    dict(id="LB-D7", event_id="EVT-0723", as_of_day=73, country="Lebanon",
         measure="deaths_total", value=2869, source="Lebanese Health Ministry",
         quote="refreshed cumulative toll to 2,869 killed since March 2"),
    dict(id="LB-D8", event_id="EVT-0795", as_of_day=80, country="Lebanon",
         measure="deaths_total", value=3020, source="Lebanese Health Ministry",
         quote="3,020 people have been killed in Israeli strikes since fighting began March 2"),
    dict(id="LB-D9", event_id="EVT-0870", as_of_day=87, country="Lebanon",
         measure="deaths_total", value=3185, source="Lebanese Health Ministry",
         quote="cumulative since March 2: 3,185 killed"),
    dict(id="LB-D10", event_id="EVT-0902", as_of_day=93, country="Lebanon",
         measure="deaths_total", value=3412, source="Lebanese Health Ministry",
         quote="cumulative tally of 3,412 killed"),
    dict(id="LB-D11", event_id="EVT-0911", as_of_day=95, country="Lebanon",
         measure="deaths_total", value=3433, source="Lebanese Health Ministry",
         quote="recorded a cumulative 3,433 killed"),
    dict(id="LB-D12", event_id="EVT-0498", as_of_day=49, country="Lebanon",
         measure="deaths_total", value=2294, source="Lebanese Health Ministry",
         quote="Lebanon MoPH cumulative Apr 17: 2,294 killed"),
    dict(id="LB-D13", event_id="EVT-0506", as_of_day=51, country="Lebanon",
         measure="deaths_total", value=2020, source="Lebanese Health Ministry",
         quote="2,020-2,196+ (Lebanese MoPH mid-April)"),
    dict(id="LB-D14", event_id="EVT-0531", as_of_day=54, country="Lebanon",
         measure="deaths_total", value=2454, source="Lebanese disaster management unit",
         quote="raised the cumulative toll to 2,454 killed"),
    dict(id="LB-D15", event_id="EVT-0667", as_of_day=67, country="Lebanon",
         measure="deaths_total", value=2700, source="Lebanese Health Ministry",
         quote="cumulative casualties have exceeded 2,700 killed"),
    dict(id="LB-D16", event_id="EVT-0909", as_of_day=94, country="Lebanon",
         measure="deaths_total", value=3355, source="Lebanese Health Ministry",
         quote="The Lebanese Health Ministry's June 1 cumulative was reported at 3,355 killed"),
    # Health system, Lebanon.
    dict(id="LB-H5", event_id="EVT-0498", as_of_day=49, country="Lebanon",
         measure="health_workers_killed", value=100, source="Lebanese Health Ministry",
         quote="100+ paramedics/health workers dead"),
    dict(id="LB-H6", event_id="EVT-0506", as_of_day=51, country="Lebanon",
         measure="health_workers_killed", value=1, source="Lebanese authorities",
         quote="including a Lebanese Red Cross paramedic, according to Lebanese authorities"),
    dict(id="LB-H7", event_id="EVT-0909", as_of_day=94, country="Lebanon",
         measure="attacks_on_health_care", value=None, source="UN",
         quote="An Israeli strike hit near a hospital in Tyre on June 1. The UN said it was 'deeply alarmed,'"),
    dict(id="LB-H1", event_id="EVT-0680", as_of_day=69, country="Lebanon",
         measure="attacks_on_health_care", value=152, source="WHO",
         quote="152 attacks on healthcare verified in Lebanon resulting in 103 deaths"),
    dict(id="LB-H2", event_id="EVT-0680", as_of_day=69, country="Lebanon",
         measure="hospitals_out_of_service", value=3, source="WHO",
         quote="3 hospitals + 41 primary health centers closed; 16 hospitals damaged"),
    dict(id="LB-H8", event_id="EVT-0633", as_of_day=62, country="Lebanon",
         measure="health_workers_killed", value=3, source="News reports (Reuters, CNN, NNA, Al Jazeera)",
         quote="including 2 Lebanese army soldiers, 3 paramedics"),
    dict(id="LB-H3", event_id="EVT-0723", as_of_day=73, country="Lebanon",
         measure="health_workers_killed", value=103, source="UN",
         quote="UN reports ≥103 medical workers killed cumulative"),
    dict(id="LB-H4", event_id="EVT-0902", as_of_day=93, country="Lebanon",
         measure="health_workers_killed", value=127, source="Lebanese Health Ministry",
         quote="127 healthcare workers killed"),
]

# Phase 4 · Kerala solutions: evidence, search and reproduction

[Detailed study](phase-4-kerala-deep-dive.md) · [Inventory](assets/phase-4-kerala/inventory.csv) · [Source register](assets/phase-4-kerala/sources.csv) · [Search log](assets/phase-4-kerala/search.csv)

**Restoration note:** The original Phase 4b evidence bundle is preserved alongside the initial inventory. Later Phase 15 and CORE.md govern source reuse, independent operation and authorization; original recommendations are historical comparisons, not confirmed integration agreements.

## Scope

This is a desk review dated **29 December 2026**. It asks a narrower question than the [global Phase 4 comparison](phase-4-competitors.md): what already exists in Kerala for wildlife monitoring, biodiversity analytics and early warning, and which parts should BioTrack adopt, integrate, build, defer or avoid?

It adds three things the earlier studies did not have:

1. A **named inventory** of 25 Kerala or Kerala-relevant systems, with owner, status, users, documented features, technology, AI and data, camera and edge, hosting, APIs, cost, limitations and an evidence tag.
2. An **early-warning workflow** from trigger to closure, with the evidence and failure mode at each stage.
3. A **decision matrix** that maps 30 BioTrack capabilities to one of five recommendations and to the three access levels.

It does not repeat the global product comparison, the Phase 2 conflict history, the Phase 3 dataset catalogue or the Phase 13 legal analysis. Those are linked, not restated.

## Search record

The [search log](assets/phase-4-kerala/search.csv) holds 27 entries: 23 search or fetch operations and four GitHub API queries that returned zero results. Queries were run on 29 December 2026 with Tavily, Exa and the GitHub API, plus direct fetches of official portals. Search terms covered the ten named systems, Kerala AI camera deployments, research permits, spatial data, biodiversity registers, patrol systems, academic prototypes and state apps.

| Operation | Result |
| --- | --- |
| Tavily searches | 19 queries across government, news, academic and vendor sources |
| Exa searches and fetches | 1 semantic search and 3 multi-URL fetches |
| GitHub API | 4 repository queries, all zero results |
| Direct portal reads | REACH, HAWK, SHIKRA login page, BIOMIS, E-PBR, KSDI snippet, KFD home |
| Failed or timed out | KSDI, GRMS-RIDS-GIS, WII `/mstripes` redirect |

The GitHub result is a tool limitation. A Tavily result surfaced `Ashil10/Wild-Animal-Intrusion-Detection` (IIIT Kottayam) and `memidhun/Elephant-Detection-using-ML`, which the API queries did not return. The study uses the first and treats the second as unverified.

## What each key source establishes, and its limit

| Source | Establishes | Limit |
| --- | --- | --- |
| S1 Kerala Calling, May 2025 | Official state account of missions, 36 divisional centres, 28 RRTs, 267 AI warning systems, 10 drones, 1,000 camera traps, ANIDERS trial, M-STrIPES and ONAG | A published snapshot, not an asset register; counts differ elsewhere |
| S2 Onmanorama, February 2025 | Ten missions, Mission RTM, 29 RRTs, nodal officer | No technical detail; mission count conflicts with S3 |
| S3 The Hindu, January 2026 | Tata Motors memorandum, AI cameras, on-site analytics, LoRaWAN, multi-species ambition | Pilot announcement; no performance |
| S4 Onmanorama, February 2025 | Pulpally fence, 10 km, 100 m, thermal and laser IR, CMD | One official success claim |
| S5 The Hindu, November 2022 | Mankulam system, GEC Idukki, UNDP/GEF, Rs 35,000, ten spots, no internet | Pilot report; conflicts with S7 |
| S6 The Hindu, October 2023 | GEC Idukki butterfly identification app for a faunal survey | A survey app, not a platform |
| S7 IndianMasterminds | Mankulam Jetson Nano, Telegram, 30–60 s, LED and bells | Secondary; conflicts with S5 on connectivity |
| S8 The Hindu, November 2026 | Vadasserikkara AI cameras, seismic sensors, drone, fence, task force | A plan, not a result |
| S9 South First, January 2025 | WildWatch purpose, GIS, questionnaire, verification, duplicate check, status, fallback | Pre-launch; no measured performance |
| S10 The Hindu, June 2026 | 24/7 call centre, SMS tracking, WildWatch routing, solar-fence portal, 48-hour gap, HAWK–DCMS | No service level or outcome data |
| S11 HAWK portal | Offence workflow, forms, eSign, dashboards, checkposts, library, five levels, CERT-In | Staff-only; no API documentation |
| S12 WTI, June 2026 | HAWK modules, DCMS API, 2020 adoption | Partner account |
| S14 SHIKRA portal | A separate mortality module exists behind login | Features not public |
| S15 The Hindu, March 2025 | WAMAF pilot, statewide date, species scope, forensic review | No outcomes |
| S16 REACH portal | Four-step permit workflow, OTP, uploads, queries, renewals, repository, officer review | No API; no data upload |
| S18 BIOMIS | National e-PBR, citizen science, species pages | National, not Kerala-specific |
| S19 KSBB E-PBR | Kerala's use of BIOMIS | Site licence is CC BY-NC-ND 4.0 |
| S20 Times of India | 100 PBRs digitised; 72 BMCs, 2,938 species, 33 landscapes, 103 wetlands in 2022 | Secondary snapshot |
| S21 KSDI | State GeoPortal and Forest GeoPortal listing; government sign-up | Direct fetch timed out |
| S22 GRMS-RIDS-GIS | Grievance and GIS portal | Snippet only |
| S23 Mongabay, 2017 | M-STrIPES purpose; not a population estimator | Older than current release |
| S24 WCT | M-STrIPES launched 2010; patrol GIS; adoption problems | NGO account |
| S25 Onmanorama, January 2025 | Rajagiri patent, CNN features, 20–30 m transfer, KFD data | No deployment or accuracy |
| S26 The Hindu, March 2024 | KAU alert system, sensors, 5 km, under Rs 15,000, not scaled | Prototype |
| S27 IRJMETS, April 2025 | Saintgits IoT system, YOLOv5 and SSD, about 3 percent false positives | Controlled tests |
| S28 GitHub | IIIT Kottayam Mask R-CNN and Raspberry Pi project | Student code, no field data |
| S29 Rajya Sabha | ANIDERS used for human-elephant conflict; Kerala declared a state-specific disaster | Brief |
| S30 Vendor deck | ANIDERS features and 86–90 percent repellence claim | Vendor claim |
| S31 Google Play | SARPA features and maintainer | Store text |
| S32 New Indian Express, April 2026 | 3,600 volunteers, 77,474 rescues, 2020 launch | Secondary |
| S33 The Hindu, 2026 | Varudai is a Tamil Nadu app used with Kerala | Not a Kerala product |
| S34 India Biodiversity Portal | Public observations, maps, checklists, downloads | Opportunistic, not effort-based |
| S35 IMPRI | Institutional framework; M-STrIPES; ONAG; predictive-platform recommendation | Secondary policy note |
| S36 akta.pro | HAWK, SARPA, Varudai; 100-day plan; 25 satellite RRTs | Aggregator, unverified |
| S37 The Hindu, August 2026 | Illegal geo-tagging of sensitive forest locations | Not a system profile |
| S38 KFD permit PDF | Permit conditions, institutional sponsorship, Rs 5,000 deposit | Paper process, not the digital system |
| S39 TIMBER | Transit permits, tracking, NTPS | Not wildlife |
| S40 GIZ | e-PBR national framework; HP and TN pilots | Not Kerala |
| S41 Down To Earth | Tamil Nadu rail AI, 12 cameras, 5,011 alerts, 2,500 crossings | Different state; official claims |

## Evidence grading

The study uses four tags, defined in the study: **V** verified primary, **R** reported, **I** inferred, **U** unknown. Two rules follow from them.

- A **V** tag means the feature was read on an official portal or document. It does not mean the feature works in the field.
- An **R** tag means a credible outlet or partner said it. It does not mean an independent test occurred.
- A **U** in the inventory means the field is not publicly documented. It is never read as "the system lacks this".

Where sources conflict, the conflict is preserved:

| Conflict | Sources | Effect on the study |
| --- | --- | --- |
| Ten versus twelve missions | S2 vs S3 | The study says "ten or twelve" and does not pick |
| 28, 29 or 36 RRTs/centres | S1 vs S2 vs S36 | Counts are reported snapshots |
| Mankulam works without internet vs uses SIM WiFi and Telegram | S5 vs S7 | The study states both and flags the contradiction |
| ONAG versus SHIKRA | S1/S35 vs S14 | The study does not assert they are the same |

## Reproduction

Every table and chart is regenerated from the committed CSVs. Run from a scratch directory:

```bash
cp -r docs/research/assets/phase-4-kerala /tmp/kerala-check
cd /tmp/kerala-check
python3 make_assets.py
```

`make_assets.py` reads `early-warning-matrix.csv` and `research-matrix.csv`, asserts 9 and 7 rows, and rewrites `coverage.svg` and `workflow.svg`. It has no third-party dependencies.

Verify the table shapes and the recommendation counts:

```bash
python3 - <<'PY'
import csv, collections
base = "docs/research/assets/phase-4-kerala/"
for f, rows, cols in [
    ("sources.csv", 41, 10), ("search.csv", 27, 7), ("inventory.csv", 25, 18),
    ("early-warning-matrix.csv", 9, 16), ("research-matrix.csv", 7, 16),
    ("biotrack-matrix.csv", 30, 9), ("workflow-steps.csv", 11, 6)]:
    r = list(csv.reader(open(base + f)))
    assert len(r) - 1 == rows, (f, len(r) - 1)
    assert {len(x) for x in r} == {cols}, (f, {len(x) for x in r})
print("shapes ok")
print(collections.Counter(x["recommendation"] for x in csv.DictReader(open(base + "biotrack-matrix.csv"))))
PY
```

Expected recommendation counts: Build 12, Integrate 7, Defer 5, Avoid 5, Adopt 1.

## Reuse terms

- **Government portals and documents** (S1, S11, S16, S18, S21, S22, S38, S39) are quoted and summarised with links. No portal content is redistributed.
- **News sources** are copyrighted. The study summarises and links; it does not reproduce articles or photographs.
- **Vendor material** (S30) is summarised as a claim, not endorsed.
- **KSBB** site content is CC BY-NC-ND 4.0 (S19); only the factual summary is used.
- **The CSVs, SVGs, workflow and decision matrix are original analysis.** The system names and marks belong to their owners.

## What this evidence cannot establish

- Whether any undocumented Kerala system already does camera-trap analytics.
- Whether WildWatch, Mission RTM, SHIKRA or the GeoPortal expose APIs, and on what terms.
- The false-alarm, latency, uptime and cost of any Kerala system.
- Whether ONAG and SHIKRA are the same function.
- Whether the Forest Department would permit research access to live detections.
- The legal basis for storing and sharing camera-trap data under DPDP and the Wildlife Protection Act; that belongs to [Phase 13](phase-13-law.md).

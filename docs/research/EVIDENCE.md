# Initial evidence review

**Scope update (29 December 2026):** See [CORE.md](../../CORE.md#users-access-and-deployment) for the owner-approved access levels and manual/automatic warning requirements. These are product decisions, not newly verified evidence; the evidence and field-validation limitations below remain unchanged.

Full study index: [README.md](README.md). Evidence state and remaining needs: [STATUS.md](STATUS.md). Document conventions: [STYLE.md](STYLE.md).

The repository contained a project description and agent instructions. The missing pieces were a research method, evidence for design choices and a local baseline. This targeted review inspected primary technical documentation and source files linked below. It did not test software or evaluate field footage.

## Findings and limits

| Source inspected | What it establishes | Implication for BioTrack |
| --- | --- | --- |
| TDWG Camtrap DP schemas for [deployments](https://github.com/tdwg/camtrap-dp/blob/main/deployments-table-schema.json), [media](https://github.com/tdwg/camtrap-dp/blob/main/media-table-schema.json) and [observations](https://github.com/tdwg/camtrap-dp/blob/main/observations-table-schema.json) | A deployment can link files and observations. Observations can describe blanks, humans or animals and include counts. | Test whether a corrected observation can be traced back to its file and deployment after export. Preserve multiple observations per file. |
| camtrapR [recordTable](https://github.com/cran/camtrapR/blob/master/R/recordTable.R) and [cameraOperation](https://github.com/cran/camtrapR/blob/master/R/cameraOperation.R) | Temporal grouping can compare against the last record or last independent record. Operational effort can account for malfunction periods. | Document both the time interval and reference record. Check downtime before comparing sites. These functions do not establish an optimal interval for Kerala. |
| [MegaDetector overview](https://github.com/agentmorris/MegaDetector#whats-megadetector-all-about) and [SpeciesNet overview](https://github.com/google/cameratrapai#overview) | MegaDetector detects animals, people and vehicles. SpeciesNet describes a detector followed by a classifier. | Measure animals lost at detection and species errors after detection separately. Also evaluate the entire workflow against all labeled encounters. Neither overview establishes local accuracy. |
| [WILDS iWildCam implementation](https://github.com/p-lambda/wilds/blob/main/wilds/datasets/iwildcam_dataset.py) | The modified 2020 benchmark describes 186 classes, RGB inputs, camera location metadata, accuracy, macro recall and macro F1. | Use location IDs to design independent test sets. Macro scores give each class equal weight. The file alone cannot establish coverage of Kerala taxa, infrared conditions or monsoon footage. |

## Why the counting rule matters

Illustrative arithmetic only. One station records the same species at 09:00, 09:20 and 09:40. Suppose the independence interval is 30 minutes.

- Comparing with the **previous sighting** yields one event. Both gaps are 20 minutes.
- Comparing with the **previous independent event** yields two events. The final sighting is 40 minutes after the first.

Over ten active camera-trap nights, the corresponding rates are 10 and 20 events per 100 active camera-trap nights. Only the counting rule changed. Neither figure tells us how many individual animals live there.

## Evidence still needed

Direct access to the Kerala Forest Department site, PRISMA scoping guidance, arXiv, Wildlife Insights and LILA was blocked during this pass. The technical sources above were available through GitHub. The next review should prioritize local survey reports, peer-reviewed ecological methods and documented responder procedures. Record source versions before any benchmark.

Treat the suggested 90% blank rate, species coverage, time savings and useful warning interval as open questions. No Kerala dataset, interviews, field results or alert trials were available in the repository. A simulated notification can demonstrate software behavior only. Evidence of reduced conflict would require a separate field study.

## Phase 1 · Kerala field evidence

The [regional study](phase-1-kerala.md) compares five small-carnivore lists, examines survey bias and separates wildlife presence from reported conflict. See the [source register](assets/phase-1/sources.csv), [selection and reuse notes](phase-1-methods.md) and [paired-camera effort example](phase-1-field.md). The local blank rate, review time and operational alert window remain unmeasured.

## Phase 2 · Conflict and early warning

The [Kerala study](phase-2-conflict.md) separates reported harm, applications and warning opportunities. The [source register](assets/phase-2/sources.csv) and [review log](phase-2-methods.md) document access and limitations. The [pilot protocol](phase-2-pilot.md) is proposed. No live dispatch, response deadline or local system performance has been validated.

## Phase 3 · Wildlife datasets

The [dataset audit](phase-3-datasets.md) compares Kerala image-linked occurrences, regional camera-derived records and external camera imagery. See the [source catalogue](assets/phase-3/catalogue.csv), [methods and licence checks](phase-3-methods.md) and [local acquisition plan](phase-3-acquisition.md). Media availability and field validation remain separate decisions. The [target species audit](phase-3-species-audit.md) resolves three name conflicts, finds 18 of the 20 targets in Schedule I (2 in Schedule II) under the 2022 schedules, and flags CITES values as secondary.

## Phase 4 · Existing solutions

The [restored Phase 4b deep dive](phase-4-kerala-deep-dive.md) preserves 25 systems, 41 source records, 30 capability decisions, comparative matrices and reproducible diagrams from the research branch. See [methods](phase-4-kerala-methods.md). Integration proposals remain unverified and optional under Phase 15. No field evidence state has changed.

The [Kerala-specific companion](phase-4-kerala-solutions.md) adds eight named or grouped local solutions/programmes and the departmental monitoring baseline, with [source access and reuse limits](assets/phase-4/kerala-sources.csv) and a [search log](assets/phase-4/kerala-search.csv). Official descriptions and historical reports establish feature overlap, not current uptime, interoperability, operational approval or uniqueness. The research application portal was evidenced through indexed public text, not an authenticated workflow.

The [competitor review](phase-4-competitors.md) compares desktop, hosted, connected and operational alternatives. The [evidence register](assets/phase-4/sources.csv) and [methods](phase-4-methods.md) distinguish product documentation, pinned code and published studies. The [trial](phase-4-trial.md) is proposed. No local product ranking or performance result has been established.

## Phase 5 · Detection and tracking

[Phase 5 · Wildlife detection and tracking](phase-5-detection.md) · [Evidence and methods](phase-5-methods.md) · [Field benchmark](phase-5-benchmark.md)

[Sources](assets/phase-5/sources.csv) · [Detector comparison](assets/phase-5/detectors.csv) · [Burst count evidence](assets/phase-5/burst-counts.csv) · [Public prediction audit](assets/phase-5/routing.csv)

## Phase 6 · Species classification and identification

[Phase 6 · Species classification and identification](phase-6-identification.md) · [Evidence and methods](phase-6-methods.md) · [Kerala trial](phase-6-trial.md)

[Target coverage](assets/phase-6/coverage.csv) · [Source register](assets/phase-6/sources.csv) · [Reproducible audit](assets/phase-6/audit.py) · [External benchmark](assets/phase-6/transfer.csv)

## Phase 7 · Ecological analytics and biodiversity metrics

[Phase 7 · Ecological analytics and biodiversity metrics](phase-7-ecology.md) · [Calculation rules](phase-7-protocol.md) · [Evidence and reproduction](phase-7-methods.md)

[Source register](assets/phase-7/sources.csv) · [Published table extract](assets/phase-7/ranthambhore.csv) · [Synthetic sensitivity analysis](assets/phase-7/rates.csv) · [Calculation script](assets/phase-7/analyse.py)

## Phase 8 · GIS and spatial wildlife analytics

[Phase 8 · GIS and spatial wildlife analytics](phase-8-gis.md) · [Kerala map](assets/phase-8/kerala.svg) · [Field protocol](phase-8-protocol.md) · [Evidence and reproduction](phase-8-methods.md)

[Sources](assets/phase-8/sources.csv) · [Input hashes](assets/phase-8/inputs.csv) · [Reference GeoJSON](assets/phase-8/kerala-grid.geojson) · [Grid sensitivity](assets/phase-8/grids.csv)

## Phase 9 · Real-time alerts and connectivity

[Phase 9 · Real-time alerts and connectivity](phase-9-alerts.md) · [Field protocol](phase-9-protocol.md) · [Evidence and replay](phase-9-methods.md)

[Sources](assets/phase-9/sources.csv) · [Queue scenarios](assets/phase-9/scenarios.csv) · [Shared outages](assets/phase-9/shared.csv) · [Offline calculations](assets/phase-9/replay.py)

## Phase 10 · Edge computing and hardware deployment

[Study](phase-10-edge.md) · [Field protocol](phase-10-protocol.md) · [Evidence and reproduction](phase-10-methods.md) · [Source register](assets/phase-10/sources.csv)

Field studies identify capture delay, transfer and battery service as independent constraints. The 2020–2024 POWER replay covers three distinct regional series across four Kerala reference areas. Its 540 scenarios test sensitivity to load, panel access and usable reserve. They provide no site uptime estimates. Camera compatibility, wet-season performance, local costs and operator acceptance remain unverified.

## Phase 11 · System architecture and technology stack

[Study](phase-11-architecture.md) · [Design contracts](phase-11-protocol.md) · [Evidence and calculations](phase-11-methods.md) · [Source register](assets/phase-11/sources.csv)

The proposed pilot compares existing tools with a modular application, local journals and reserved live processing. Nine illustrative workload cases show how sustained arrivals affect recovery after a processing outage. The 22 failure cases remain unexecuted. No implementation, deployment or final stack decision is implied.

## Phase 12 · UI/UX and dashboard design

[Research](phase-12-ux.md) · [Usability trial](phase-12-trial.md) · [Methods](phase-12-methods.md) · [Sources](assets/phase-12/sources.csv)

Two original static concepts separate historical review and incident acceptance. Ten solid text colour combinations were checked mathematically. The 18 proposed tasks require local validation. No users, live alerts or production interfaces were tested.

## Phase 13 · Privacy, security, ethics and law

[Study](phase-13-privacy.md) · [Legal evidence](phase-13-law.md) · [Incident procedure](phase-13-protocol.md) · [Source register](assets/phase-13/sources.csv)

The review separates Kerala field permissions, incidental personal data, ecological sensitivity, research reuse and response authority. DPDP commencement and rule details require a controlling Gazette refresh. All 12 proposed approvals remain pending. The 18 synthetic incident scenarios have not been executed.

## Phase 14 · Testing, evaluation and validation

[Study](phase-14-testing.md) · [Validation protocol](phase-14-protocol.md) · [Evidence and reproduction](phase-14-methods.md) · [Acceptance matrix](assets/phase-14/validation-matrix.csv) · [Sources](assets/phase-14/sources.csv)

The study adds a five-layer validation scheme (component, integration, offline model evaluation, field acceptance, production monitoring), a per-module acceptance matrix and disaggregated-reporting rules drawn from ISO/IEC/IEEE 29119, ISO/IEC 25010 and the NIST AI RMF. Reproducible sample-size and zero-failure calculations set precision expectations before fieldwork. No component, model, dataset or alert was tested; every acceptance limit remains to be agreed locally.

## Phase 15 · Software reuse and self-hosted integration

[Study](phase-15-reuse.md) · [Evidence and reproduction](phase-15-methods.md) · [Integration plan](phase-15-integration.md) · [Component register](assets/phase-15/components.csv) · [Kerala availability](assets/phase-15/kerala-availability.csv) · [Sources](assets/phase-15/sources.csv)

Sixteen Kerala systems were audited: none exposes public source code, and only M-STrIPES offers downloadable software (a closed Windows installer and Android app). The study assesses 64 reusable components and 55 repository licences. Twenty can be reused directly, nine self-hosted, three modified and two built; twenty-five are deferred and five rejected. Six PoC probes passed in GitHub Actions run 52516705363: Camtrap DP validation, Apprise parsing, SQLite WAL resume, ONNX CPU inference, a licence gate and FFmpeg frame extraction. No wildlife model ran on Kerala footage, no camera or database was deployed, and no legal opinion was obtained.

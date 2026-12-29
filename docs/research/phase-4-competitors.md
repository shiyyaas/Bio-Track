# Phase 4 · Existing solutions and competitors for BioTrack

**Decision** — Benchmark AddaxAI Desktop for survey review and AddaxAI Connect with EarthRanger for connected monitoring before designing a new platform. Test Nightjar as a hardware and service alternative. Start with an adapter and a local evaluation dataset if the existing tools pass. Keep the implementation stack open.

[Evidence matrix](assets/phase-4/matrix.csv) · [Source register](assets/phase-4/sources.csv) · [Comparative trial](phase-4-trial.md) · [Methods and costs](phase-4-methods.md)

**Kerala-specific follow-up (29 December 2026):** [Initial comparison of local solutions](phase-4-kerala-solutions.md) documents AI warning projects, BIOMIS, the Forest Department research application platform, and official GIS systems. Compare these against BioTrack before implementing overlapping features. Current operation and integration remain unverified. For the expanded 25-system inventory, matrices and diagrams, see the [restored detailed Kerala comparison](phase-4-kerala-deep-dive.md); its historical integration proposals are constrained by [Phase 15](phase-15-reuse.md).

## What changes for BioTrack?

[CORE.md](../../CORE.md) combines archived survey work and live response. The strongest competing workflow already covers both. Connect supports historical card uploads, detection, human verification, camera health, maps, exports and selective alerts. The desktop application covers disconnected review. A team selecting those two products still needs to verify how corrections, camera identities and effort transfer between them.

Three decisions deserve local evidence before development.

1. **Adopt** an existing reviewer if field teams can repair metadata, correct rare-species labels and export a complete survey without losing records.
2. **Integrate** an existing alert feed if it can meet the division's authorization, privacy, timing, correction and outage requirements. Preserve the original operating procedure during tests.
3. **Build** only capabilities that fail a documented acceptance test. Strong candidates are local calibration for Western Ghats species, reconciling uncertain camera effort and linking a corrected observation to a response team's acknowledgement. These are hypotheses about unmet needs.

![Documented overlap across desktop tools, survey platforms, monitoring systems, models and Kerala operations](assets/phase-4/comparison.svg)

Each circle has a source ID in the [underlying CSV](assets/phase-4/matrix.csv). A dash can mean insufficient evidence or an irrelevant capability. The chart cannot rank products. For example, a detector can be useful even when it has no dashboard.

## 1. Closest alternative · AddaxAI and AddaxAI Connect

### The analyst at a forest station

[AddaxAI](https://addaxdatascience.com/addaxai/) runs locally after installation on Windows, macOS and Linux. It supports photos and videos, similarity-based review, batch corrections, event grouping, maps and activity plots. It exports CSV, Timelapse and Camtrap DP. Its [project workflow](https://docs.addaxai.com/docs/guides/build-a-project) connects sites, deployments, files and detections. Test the entire workflow with connectivity disabled after model provisioning.

The [model catalogue](https://docs.addaxai.com/docs/reference/model-zoo) lists **Central India IND-ADS-v1**, a SpeciesNet adaptation advertised with 40 classes and 1.1 million training images. This makes it a candidate for regional testing. Neither label coverage for all [20 Phase 3 groups](assets/phase-3/coverage.csv) nor performance on Kerala infrared footage follows from the catalogue. Obtain the label map, weight terms and training geography before evaluation. Compare with global SpeciesNet on identical held-out sites, including unknowns.

### The connected control room

[Connect](https://addaxdatascience.com/addaxai-connect/) is a separate self-hosted application. Its [camera requirements](https://connect.addaxai.com/camera-requirements/) include compatible FTPS devices or the documented SPARROW route. GPS and health data depend on camera capabilities. The [architecture](https://connect.addaxai.com/architecture/) separates ingestion, detection, classification and notification workers. A reviewer can override predictions. The map, activity analytics and health views already cover substantial BioTrack scope.

| Question | Verified evidence | BioTrack implication |
| --- | --- | --- |
| Could importing an old SD card page a ranger? | The [upload guide](https://connect.addaxai.com/upload-sd-card/) specifies suppression. In the inspected classification worker, CL lines 129 and 229–234 gate notifications by bulk origin. | Preserve this behavior. Independently test delayed cellular uploads and unknown source information. |
| Can operators target alerts? | RULE lines 1–23 document site, time, group size, thresholds, rarity and species/site cooldown. A queued message starts cooldown. | Test whether a failed delivery or changed exposure during cooldown needs another route. Queue status does not establish that a person acted. |
| What happens after a correction? | The [EarthRanger guide](https://connect.addaxai.com/integrations/earthranger/) describes one-way events through Gundi. A sent event stays unchanged. Missing site/GPS can skip mapped alerts. | Test a second linked correction, recipient acknowledgement and an exception queue. This finding concerns this connector only. |
| Is blurring sufficient? | [Privacy settings](https://connect.addaxai.com/privacy/) describe default display blurring, retention of originals and logged administrator access. Detection misses can leave people visible. | Audit the original, exported file, thumbnail, notification and backup separately using approved test media. |
| Can we supply a local interface? | The [custom front end guide](https://connect.addaxai.com/own-front-end/) permits a viewer application and warns that routes can change. | Prototype read-only access first. Pin versions and test compatibility before upgrading. Verify write permissions separately. |

### Counting rules can change a report

The [desktop event implementation](https://github.com/PetervanLunteren/AddaxAI/blob/7fcf43fc76e510a18ac17943a15080d843d16461/backend/app/api/crud/independent_events.py) compares each sequence with the end of the previous one. For a positive interval, a gap exactly equal to it remains within the event. The inspected Connect query (IND lines 66–79) also uses a strict greater-than boundary. Maximum observed group size and event count are distinct outputs.

Consider single-frame records at 09:00, 09:30 and 10:00 with counts 1, 3 and 2. Under a rolling 30-minute rule with a strict greater-than boundary this yields one event and a maximum count of three. A rule starting a new event at **at least** 30 minutes yields three events. Both are illustrative calculations from definitions. Record the rule, comparison operator and reference timestamp with every published rate.

Desktop handles paired folders and card rollovers (NIGHT). Connect uses inclusive deployment days with explicit or inferred endpoints (EFF). A known mid-deployment outage may be invisible from first and last photos. Use the [Phase 1 paired-camera example](phase-1-field.md) to test what survives export before writing another calculator.

## 2. Alternative survey tools

| Product | Best comparison | What to verify before adoption |
| --- | --- | --- |
| [Timelapse](https://timelapse.ucalgary.ca/) | Local manual review baseline. Query detections, inspect boxes and video frames, form episodes and export CSV. Its [recognition guide](https://timelapse.ucalgary.ca/imagerecognition/) describes AddaxAI handoff. | Measure reviewer time with and without AI. Follow the documented invocation path and check that corrections stay linked. |
| [Camelot](https://camelotproject.org/) | Local data stewardship, shared annotation, metadata checking and reports for PRESENCE or camtrapR. | Check current packaging, team access without internet and mapping of missed detections and downtime. |
| [Wildlife Insights](https://doi.org/10.1017/s0376892919000298) | Hosted processing, shared archives, prediction review and publication governance. SpeciesNet documentation confirms the relationship. | Obtain current upload, embargo, retention, deletion and pricing terms before using field data. Historical publication rules cannot establish current policy. |
| [Agouti](https://doi.org/10.2903/sp.efsa.2023.en-8217) | Collaborative annotation and AI-assisted identification. Camtrap DP documentation lists export support. | Check species catalogue, supported languages and whether a round trip preserves reviewer evidence. |
| [TRAPPER](https://gitlab.com/trapper-project/trapper) | Self-managed spatial survey alternative. The [design paper](https://doi.org/10.1111/2041-210x.12571) describes web maps, flexible protocols, photographs, video and collaboration. | Check maintenance burden and schema version. Validate video sequence semantics alongside stills. |
| [Animl](https://github.com/tnc-ca-geo/animl-frontend) | Cloud review with model-assisted labels, configurable pipelines, mixed inputs and a [GraphQL API](https://github.com/tnc-ca-geo/animl-api). | TNC's code licence limits reuse including commercial and promotional purposes. Check intended use and hosting before implementation. |

A [2022 independent evaluation](https://doi.org/10.1111/2041-210x.14044) reported better blank/animal performance for some tools than species recall for several classifiers on its study data. This supports separate tests for triage and classification. Historical results cannot rank current releases in Kerala.

## 3. Connected cameras and response

| Alternative | Documented value | Decisive local question |
| --- | --- | --- |
| [TrailGuard and Nightjar IQ](https://nightjar.tech/faq) | Camera-side screening, server classification, Telegram/email, health monitoring, EarthRanger feed and configurable privacy. The vendor describes roughly 30 seconds in good cellular coverage. No signal means no live alert. | At each authorized test location, what fraction of opportunities reaches a decision-maker in time? Check hosting region, lost connectivity and export on termination. |
| [Conservation AI](https://doi.org/10.3390/conservation4040041) | Published case studies describe conventional and thermal inputs for live and retrospective processing. | Demonstrate the exact species and modality. Thermal and near-infrared camera-trap images require separate validation. |
| [wpsWatch](https://www.wildlifeprotectionsolutions.org/our-work/wpswatch) | WPS describes image review, animal identification, alerts and equipment status. | Request an operator walkthrough, export sample, offline behavior and written service costs. Public text was limited. |
| [EarthRanger](https://www.earthranger.com/) | Field observation collection offline with later sync, a shared map, patrol history and movement alerts. Its [FAQ](https://www.earthranger.com/faqs) describes a cloud service without a software fee. | Test an authorized incident handoff and how responsibility transfers across shifts. Offline field capture does not establish offline camera inference. |
| [Gundi](https://projectgundi.org/) | Platform for translating sensor events between systems. Connect's EAR worker posts events and attaches images through Gundi. | Confirm supported endpoints and identifiers, retries and update semantics. No Kerala endpoint was verified. |

[Phase 2](phase-2-conflict.md) documents the relevant local alternatives. Kerala reports divisional operations centres, RRTs, AI warning devices and M-STrIPES field reporting. ONAG records wildlife deaths. Treat field records, warnings and confirmed outcomes as different information flows. The baseline is a division's existing process, including calls and patrols. Do not assume that staff use EarthRanger, that every device is connected or that M-STrIPES accepts external writes.

## 4. Reusable model components

[MegaDetector](https://github.com/agentmorris/MegaDetector) detects animals, people and vehicles. [SpeciesNet](https://github.com/google/cameratrapai) adds classification and can use geographic filtering and taxonomic rollup. A geographic filter that changes an unlikely species label serves a different purpose from a hazard boundary triggering an alert. Preserve raw candidates, final label, model version, geographic inputs and reviewer correction. Test plausible range extensions and ambiguous small carnivores rather than silently discarding them.

Start Phase 5 with a fixed manual reference set, MegaDetector triage and the two candidate classifiers where terms allow. Keep video tracking as a separate test. A sequence maximum does not establish persistent identity across frames. No competitor reviewed here has been independently validated by BioTrack on local footage.

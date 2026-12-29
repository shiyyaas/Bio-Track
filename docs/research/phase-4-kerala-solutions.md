# Phase 4 · Kerala-specific solutions: initial comparison

[Main competitor study](phase-4-competitors.md) · [Methods](phase-4-methods.md) · [Proposed trial](phase-4-trial.md) · [Source register](assets/phase-4/kerala-sources.csv) · [Search log](assets/phase-4/kerala-search.csv)

**Decision** — Investigate Kerala's existing research-permit, biodiversity, GIS and wildlife-warning systems before building duplicate functionality. BioTrack's research-first, three-access-level design is a proposed integration opportunity; it is not an established first-of-its-kind claim.

This is a preliminary desk inventory checked on 29 December 2026. It adds named Kerala projects and platforms to the international comparison. No protected account was accessed, project owner interviewed, software executed, live camera connected, alert sent or API integration tested. Current availability and deployment status are unknown where only a historical record or announcement exists.

**Expanded research restored:** [Detailed 25-system comparison](phase-4-kerala-deep-dive.md), [methods and sources](phase-4-kerala-methods.md) and [comparison assets](assets/phase-4-kerala/) extend this initial inventory. [Phase 15](phase-15-reuse.md) governs the independent self-hosted approach; access rules are in [CORE.md](../../CORE.md).

## 1. At a glance

| Area | Existing Kerala capability | What BioTrack must establish |
| --- | --- | --- |
| Wildlife warnings | AI camera projects, response centres, trial deterrent systems and divisional warning arrangements | Whether a permitted event feed can be reused and whether the complete warning lifecycle is supported |
| Research and education | BIOMIS / electronic People's Biodiversity Register; departmental research application system | Whether approved records, research status and educational summaries can be safely linked without duplicating these platforms |
| Maps and spatial analysis | Forest Geo-Portal and secure conflict hotspot GIS-MIS | Whether authorized GIS layers and aggregate outputs can be integrated under documented access terms |
| Camera-derived ecology | Departmental monitoring practice and local field studies | Whether existing software already provides traceable AI-assisted survey records, effort-aware analytics, researcher workspaces and approved exports |

## 2. Early warning and operational projects

| Project / owner | Documented features | Evidence state and limitations | BioTrack comparison / potential reuse |
| --- | --- | --- | --- |
| **AI-based wildlife monitoring — GEC Idukki / Kerala Forest Department / UNDP landscape project** | Infrared camera, network connection, AI monitoring for elephants, gaur/bison, tigers, leopards and wild boar; alerts to selected devices | K01: official project description reports an installation in Mankulam division and a 30–60 second alert objective. Current coverage, actual latency distribution, alert delivery, software, permissions and API are unknown. | Candidate for authorized camera-event integration; determine capture metadata, source identity, uncertainty, freshness, offline behaviour and manual-warning support. |
| **Pulpally AI monitoring project, Wayanad** | Announced thermal and infrared cameras, distributed acoustic sensing using fibre, central monitoring, deterrents and planned WhatsApp/Telegram notifications | K02: news report dated 25 February 2025; officials described rollout and earlier trials. No independent confirmation of operational completion, accuracy, alert delivery or current access. | Compare sensor ingestion and human handoff. Do not attempt to control deterrents or assume access to the control room. |
| **Animal Intrusion Detection and Repellent System** | Advance animal-presence detection and prevention measures | K03: government account describes trial deployment; scope, technical details and performance remain unknown. | Compare event reporting and authorized escalation; deterrent automation is outside BioTrack scope. |
| **Mission Real Time Monitoring** | Government initiative to improve advance awareness of animal movement | K03: named government programme; not a verified standalone software product. | Identify constituent systems and duty-owner workflow before treating it as a direct competitor. |
| **Existing divisional early-warning arrangements / response centres** | Field warnings and institutional response network; historical review lists multiple forest divisions | K03, K07 and [Phase 2](phase-2-conflict.md): official accounts, not an audited live deployment; the 2026 government account reports 267 AI warning systems, 10 thermal drones and 1,000 camera traps. These are statewide reported equipment counts, not verified online availability or distinct software products. | Preserve existing reporting routes and incident authority; evaluate duplicates, escalation and permission to integrate. |

## 3. Research, education and GIS platforms

| Platform | Documented features | Evidence state and limitations | BioTrack comparison / potential reuse |
| --- | --- | --- | --- |
| **BIOMIS / E-PBR — Kerala State Biodiversity Board** | Web-based state biodiversity repository, public access and citizen contributions for electronic biodiversity registers | K04: official overview inspected. Search, downloadable data, graphs, exact taxonomic coverage, licenses and API access not hands-on verified. | Prefer linking or licensed import of published biodiversity information over recreating the register. Test overlap with educational species pages, public charts and approved researcher data. |
| **Kerala Forest Department Research Application Management System** | Applicant registration; submissions, changes and renewals; official review, queries, permission issuance and reports | K05: indexed public landing page describes the workflow. Direct text-only fetch requires JavaScript; no authenticated screens or application submitted. | Research-permit approval is not automatically BioTrack dataset access. Investigate authorized federation or a consented administrative reference; do not duplicate permit issuance or assume shared credentials. |
| **Kerala Forest Geo-Portal** | Official report describes forest inventory and thematic GIS layers, selection and map overlays for field officers | K06: historical administration report extract; current portal, layers, access rights, exports, service endpoints and licensing unknown. | Evaluate approved base layers and spatial interoperability; do not expose restricted station locations or copy proprietary interface. |
| **Human–wildlife conflict GIS-MIS** | Secure statewide inventory of conflict hotspots available to wildlife wardens | K07: historical Economic Review 2022 description; current implementation, update workflow, data exchange and access scope unknown. | Compare risk-zone management, incident records and generalized research outputs. Do not assume that historic hotspots are live animal locations. |
| **Departmental wildlife monitoring programme** | Camera traps, surveys, telemetry and analysis of wildlife status and habitat | K08: official overview explains monitoring methods; [Phase 1](phase-1-kerala.md) documents specific Kerala field studies. No unified platform or automated workflow follows from this overview. | Confirm the tools researchers actually use to annotate, calculate effort, compare species and export verified observations. |

## 4. What is genuinely established?

- Kerala already has AI wildlife surveillance, government warning programmes, research permission workflows, biodiversity information and GIS infrastructure.
- There is **documented feature overlap** with both parts of BioTrack; the absence of a public feature description is not evidence the feature does not exist.
- No accessible evidence in this limited pass establishes an equivalent single system combining verified camera encounters, effort-aware ecological analytics, approved researcher access, public educational outputs and controlled manual/automatic warning operations. This is a research question, not a uniqueness claim.
- No direct source-code access, integration API, data licence, contract, field measurements or authorized user walkthrough was confirmed for these local projects.

## 5. Next research and decision gates

1. Verify each solution's operator, dates, status and public documentation; identify other Kerala projects including university and government prototypes, tenders, annual reports and public repositories.
2. Compare each feature against the current [CORE.md](../../CORE.md), marking documented, tested, not evidenced, not applicable or restricted. Evaluate research and operational paths independently.
3. Seek authorized demonstration or documentation for APIs, export formats, device protocols, offline operation, alert lifecycle, researcher approvals, GIS, species data and public publication.
4. Recommend adopt, integrate, build, defer or avoid, with evidence and dependencies. If an available system meets a requirement, prefer reuse over duplication.
5. Use synthetic or cleared fixtures to evaluate a data round-trip and permission boundary; never send real warnings, create applications or access restricted systems without approval.

The original Phase 4 field comparison is still proposed. Revisit the decision after confirming these systems' current status and permitted interfaces.

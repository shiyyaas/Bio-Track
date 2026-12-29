# Phase 15 · Software reuse, source availability and self-hosted integration

[Component register](assets/phase-15/components.csv) · [Kerala availability](assets/phase-15/kerala-availability.csv) · [Sources](assets/phase-15/sources.csv) · [Evidence and methods](phase-15-methods.md) · [Integration plan](phase-15-integration.md)

**Decision** — Build BioTrack from a small permissive core that can be downloaded, modified and self-hosted, and write only the Kerala-specific layer. The reusable core is AddaxAI for card review, MegaDetector for detection, SpeciesNet for classification, Camtrap DP for exchange, MediaMTX for camera streams, Apprise and Gotify for alerts, Keycloak for identity, PostGIS for spatial data, Leaflet for maps and FastAPI for the internal API. No Kerala government system exposes reusable source code, so BioTrack must not depend on one. AGPL, BSL, Sustainable Use and CC BY-NC components stay out of the core until a written legal decision allows them.

**What was not tested.** No MegaDetector or SpeciesNet inference was run on Kerala footage. No camera, GPU, PostGIS cluster, Keycloak realm or SMS gateway was deployed. The proof of concept tested formats, notification parsing, an offline journal, a synthetic ONNX graph and a licence gate, not wildlife accuracy. No legal opinion was obtained. "No public source" means no source found on the public web on 29 December 2026, not proof that none exists internally.

## How to read the evidence

| Tag | Meaning |
| --- | --- |
| **T** | Tested in this study's proof of concept (P1–P6) in the stated environment. |
| **V** | Verified in a primary source: repository licence metadata, an official standard, an official manual or a live portal. |
| **R** | Reported by a credible outlet or vendor, but not independently checked. |
| **I** | Inferred from two or more sources; the inference is named in the text. |
| **U** | Unknown or not publicly documented. Absence of evidence, not evidence of absence. |

**Readiness:** [Remaining validation and licence gates](phase-15-readiness.md) records the exact open items, approved candidate policy and evidence required before deployment. The core access model is [CORE.md](../../CORE.md#users-access-and-deployment); no mandatory government-system API or hosted service is permitted.

## 1. Executive summary

- **Kerala offers no reusable code.** Sixteen state or state-relevant systems were audited. None has a public repository, and none states a licence that permits modification or redistribution (V/U). M-STrIPES is the only one with downloadable software, and it is a closed desktop installer plus Android app (V).
- **Most of the platform can be assembled.** Of 64 components, 20 can be reused directly, 9 self-hosted, 3 modified and 2 built. The remaining 25 are deferred and 5 rejected. The full 13-column matrix is in [components.csv](assets/phase-15/components.csv).
- **The licences of code and model weights differ.** AddaxAI is MIT, but its model catalogue mixes MIT, Apache-2.0, CC BY-NC, CC BY-SA and AGPL weights. The closest regional model, Central India, is **CC BY-NC 4.0**, which blocks commercial reuse and needs legal review even for government use (V).
- **The tested pieces passed.** Camtrap DP validation, Apprise parsing, SQLite WAL resume, ONNX Runtime CPU inference and a licence gate passed locally. FFmpeg frame extraction is skipped locally and runs in GitHub Actions. These tests prove integration plumbing, not model quality (T).
- **The differentiated work is small but real.** Effort-aware camera-trap analytics, three-tier access, sensitive-species masking and a duty-officer acknowledgement trail are not available as a combined open component. Those are BioTrack's build scope (I).

![Reuse decisions across the 64 assessed components](assets/phase-15/licence-summary.svg)

*Figure 1. Recommendation counts. "Defer" is large because many components are useful later but add no first-release value.*

## 2. Kerala systems: what can actually be downloaded

The full audit, including stack and integration path, is in [kerala-availability.csv](assets/phase-15/kerala-availability.csv). No system has a public source repository.

| System | Source code | Downloadable software | Licence | Reusable component |
| --- | --- | --- | --- | --- |
| WildWatch | No | No | Proprietary | None verified |
| HAWK | No | No | Proprietary | DCMS court API, if access is granted |
| SHIKRA | No | No | Proprietary | None verified |
| REACH | No | No | Proprietary | Permit reference only |
| BIOMIS / e-PBR | No | No | Unclear; portal calls itself open-source | PBR reference data only |
| Kerala Forest GeoPortal | No | No | Proprietary / unclear | Map layers, if terms allow |
| M-STrIPES | No | Yes: Windows installer and Android app | Proprietary | Patrol and conflict records for comparison |
| GEC Idukki AI monitoring | No | No | Proprietary / research | None verified |
| Mission Real-Time Monitoring | No | No | Government / vendor | None verified |
| Pulpally AI fence | No | No | Government / vendor | None verified |
| Vadasserikkara plan | No | No | Government | None |
| ANIDERS | No | No | Vendor | None |
| SARPA | No | No | Proprietary | None |
| VAN System | No | No | Proprietary | None |
| TIMBER / FIREWATCH / ECOFRAME | No | No | Proprietary | Workflow patterns only |
| ONAG | No | No | Government / unclear | None verified |

**The BIOMIS wording needs care.** Its home page calls it "a unified web based interoperable collaborative & open source framework application" (V). No repository, source archive or licence was found (U). "Open-source framework" in a government portal is a description of intent, not a grant of rights. Treat the code as unavailable.

**M-STrIPES is downloadable, not reusable.** The Wildlife Institute of India publishes a desktop installer, an installation manual and an Android app (V). The manual specifies Windows 7 64-bit or later, an i5 7th-generation processor, 8 GB RAM, 512 GB disk, Java and PostgreSQL with GDAL (V). Neither the source nor a licence to modify is published, so BioTrack can read its exports but cannot reuse its code.

**REACH is a live vendor system.** The portal is developed by Leopard Tech Labs and uses MongoDB, Node.js and Vue.js (V/R). It is a permit workflow, not a camera-trap platform. BioTrack can store a permit reference and link to the record, but should not scrape or reproduce the service.

**Implication.** Every Kerala integration is an organisational integration (a memorandum, an API grant, an export agreement), not a code import. That is why the architecture keeps Kerala systems at the edge and puts no mandatory call to them in the core.

## 3. Reusable components by layer

The tables below are a compact view. Repository links, exact licence strings, evidence and modification notes are in [components.csv](assets/phase-15/components.csv).

### 3.1 Camera and gateway

| BioTrack feature | Component | Licence | Integration | Recommendation |
| --- | --- | --- | --- | --- |
| Card import and review | AddaxAI | MIT | Desktop companion; read Camtrap DP export | Reuse directly |
| Image review alternative | Timelapse | GPL-3.0 | Desktop companion | Defer |
| RTSP/ONVIF ingest | MediaMTX | MIT | Container service | Self-host |
| Low-latency gateway | go2rtc | MIT | Container service | Defer |
| Connected-camera NVR | Frigate | MIT | Container service | Self-host |
| Offline journal | SQLite | Public domain | Embedded library | Reuse directly |
| Resumable upload | tusd | MIT | Container service | Self-host |
| Private media store | SeaweedFS | Apache-2.0 | Container service | Self-host |
| Private media store | MinIO | AGPL-3.0 | Container service | Reject |
| Video decode | FFmpeg | LGPL-2.1-or-later | CLI or linked library | Reuse directly |
| Image and video I/O | OpenCV | Apache-2.0 | Python library | Reuse directly |

**Why AddaxAI first.** It already performs card import, detection, species review, verification, dashboards and export, and its code is MIT (V). The integration should be an export adapter, not a fork. If a corrected AddaxAI export round-trips through Camtrap DP without losing identifiers, corrections or effort, BioTrack should not rebuild the review UI.

**Why not MinIO.** It is AGPL-3.0 and the repository was archived in April 2026 (V). SeaweedFS is Apache-2.0, active and S3-compatible (V). The object-store interface keeps either replaceable.

### 3.2 AI processing

| BioTrack feature | Component | Licence | Integration | Recommendation |
| --- | --- | --- | --- | --- |
| Blank/animal/person detection | MegaDetector v5a | MIT | Weights and inference code | Reuse directly |
| Species classification | SpeciesNet 4.0.2a | Apache-2.0 | Weights and code | Modify and integrate |
| Regional classifier | AddaxAI Central India | CC BY-NC 4.0 | Weights | Defer |
| Regional classifier | Terai Nepal | MIT | Weights | Defer |
| Open-vocabulary embedding | BioCLIP | MIT | Weights and code | Defer |
| Box and video annotation | CVAT | MIT | Container service | Self-host |
| Annotation alternative | Label Studio | Apache-2.0 | Container service | Defer |
| Dataset curation | FiftyOne | Apache-2.0 | Python library and app | Defer |
| Experiment tracking | MLflow | Apache-2.0 | Container service | Defer |
| Data versioning | DVC | Apache-2.0 | CLI and library | Defer |
| CPU inference runtime | ONNX Runtime | MIT | Python library | Reuse directly |
| Detection training | Ultralytics YOLO | AGPL-3.0 | Python library | Reject |
| Connected workflow | AddaxAI Connect | MIT | Self-hosted service | Defer |
| Airborne detection | DeepForest | MIT | Python library | Defer |
| Research notebooks | SPARROW / PyTorch-Wildlife | MIT | Notebooks | Defer |

**The model chain.** MegaDetector finds animals, people and vehicles; SpeciesNet classifies the crop into 2,000+ labels (V). Both permit modification and redistribution under permissive licences (V). That is the baseline. A Kerala-specific classifier is a later fine-tune, not a prerequisite.

**The regional model trap.** Central India is the closest regional classifier, but it is CC BY-NC 4.0 (V). Non-commercial restrictions are not automatically satisfied by a government user, and redistribution is restricted. Terai is MIT but has only 10 classes and was trained in Nepal (V). Neither should be a core dependency before a legal review and a Kerala accuracy test.

**Why not Ultralytics.** The library is AGPL-3.0 (V). If BioTrack embeds it and offers the service over a network, the AGPL source obligation reaches the combined work. MegaDetector weights can be run through ONNX Runtime without embedding Ultralytics code, which keeps the permissive path open. Training may still use Ultralytics under a separate enterprise licence or in an isolated research environment.

### 3.3 Research and analytics

| BioTrack feature | Component | Licence | Integration | Recommendation |
| --- | --- | --- | --- | --- |
| Exchange format | Camtrap DP 1.0.2 | MIT | Schema and mapping | Reuse directly |
| Effort and encounter analysis | camtrapR | GPL (>=2) | Separate R service | Modify and integrate |
| Camtrap DP in R | camtrapdp | MIT | R library | Reuse directly |
| Occupancy modelling | unmarked | GPL (>=3) | Separate R service | Defer |
| Community ecology | vegan | GPL-2.0 | Separate R service | Defer |
| Biodiversity statistics | scikit-bio | BSD-3-Clause | Python library | Reuse directly |
| Statistical models | statsmodels | BSD-3-Clause | Python library | Reuse directly |
| Research dashboards | Apache Superset | Apache-2.0 | Container service | Defer |
| Monitoring dashboards | Grafana | AGPL-3.0 | Container service | Reject |
| Charts | Plotly | MIT | Python and JS library | Reuse directly |
| Spatial database | PostGIS | GPL-2.0 | PostgreSQL extension | Self-host |
| Web maps | Leaflet | BSD-2-Clause | JavaScript library | Reuse directly |
| Vector maps | MapLibre GL JS | BSD-3-Clause | JavaScript library | Defer |
| Sensitive-location coarsening | H3 | Apache-2.0 | Library | Reuse directly |
| Taxonomy reference | GBIF Backbone | CC BY 4.0 | Offline snapshot | Reuse directly |

**Camtrap DP is the contract.** Adopt version 1.0.2 as the only exchange format. It is MIT, has a JSON Schema profile and table schemas, and is already supported by AddaxAI, camtrapR and the `camtrapdp` R package (V). A single contract removes most point-to-point adapters.

**Keep GPL at arm's length.** camtrapR and PostGIS are GPL. Running them as separate processes or database extensions is acceptable for internal use, but a modified camtrapR distributed to another organisation must be shared under the GPL. BioTrack should call camtrapR over files or a local service, never link it into a proprietary binary.

**Do not use Grafana for research.** It is AGPL-3.0 and models time-series monitoring, not survey effort and taxonomic summaries (V/I). A small custom dashboard with Plotly is cheaper and avoids the licence question.

### 3.4 Early warning

| BioTrack feature | Component | Licence | Integration | Recommendation |
| --- | --- | --- | --- | --- |
| Notification fan-out | Apprise | BSD-2-Clause | Python library | Reuse directly |
| Self-hosted push | Gotify | MIT | Container service | Self-host |
| Self-hosted push | ntfy | Apache-2.0 | Container service | Defer |
| Rule-based routing | Node-RED | Apache-2.0 | Container service | Defer |
| Workflow automation | n8n | Sustainable Use License | Container service | Reject |
| Incident platform | EarthRanger | Apache-2.0 | Container platform | Defer |
| Conservation data bus | Gundi | Apache-2.0 | Container service | Defer |
| IoT platform | ThingsBoard | BSL-1.1 | Container service | Reject |
| MQTT transport | Mosquitto | EPL-2.0 OR BSD-3-Clause | Container service | Defer |
| Alert policy and acknowledgement | Custom | N/A | Build inside BioTrack | Build independently |

**Apprise plus Gotify covers the local path.** Apprise parses many notification schemes behind one API and is BSD-2-Clause (V). Gotify is an MIT self-hosted push server with an Android client (V). A local queue, acknowledgement and escalation table remain BioTrack code, because no open component matches a forest duty-officer handoff.

**EarthRanger and Gundi are real but heavy.** Both are Apache-2.0 and self-hostable (V). EarthRanger is a Django incident platform; Gundi is an integration bus (V). They solve multi-source operational awareness, not camera-trap research. Adopt them only if the department already runs them or a multi-agency pilot demands them. EarthRanger's React client optionally depends on closed-source Mapbox, so a MapLibre replacement or no-map deployment needs checking (V).

**n8n and ThingsBoard are not open source in the sense BioTrack needs.** n8n uses the Sustainable Use License and ThingsBoard uses the Business Source License (V). Both restrict hosting or resale. They fail the "modify and redistribute" test.

### 3.5 Platform infrastructure

| BioTrack feature | Component | Licence | Integration | Recommendation |
| --- | --- | --- | --- | --- |
| Identity and SSO | Keycloak | Apache-2.0 | Container service | Self-host |
| Identity alternative | Authentik | MIT (core) | Container service | Defer |
| Headless identity | Ory Kratos | Apache-2.0 | Container service | Defer |
| Role rules | Casbin | Apache-2.0 | Library | Reuse directly |
| Relationship authorization | OpenFGA | Apache-2.0 | Container service | Defer |
| Internal API | FastAPI | MIT | Python library | Reuse directly |
| ORM and migrations | SQLAlchemy + Alembic | MIT | Python library | Reuse directly |
| Validation | Pydantic | MIT | Python library | Reuse directly |
| Primary database | PostgreSQL | PostgreSQL | Service | Self-host |
| Cache and queue | Valkey | BSD-3-Clause | Service | Defer |
| Data package validation | frictionless | MIT | Python library | Reuse directly |
| Privacy masking | OpenCV | Apache-2.0 | Python library | Modify and integrate |
| Three-tier access and sensitive locations | Custom | N/A | Build inside BioTrack | Build independently |

**Keycloak plus Casbin.** Keycloak provides OIDC, users, groups and approval flows under Apache-2.0 (V). Casbin adds project-scoped policy rules as code (V). The three tiers in CORE become groups and policies, not a new identity system.

**Do not build authentication.** A BCA student can integrate Keycloak; writing a secure password reset, MFA and session system from scratch is a distraction and a risk.

## 4. Licence findings that change the plan

| Finding | Consequence |
| --- | --- |
| App code and model weights have separate licences | Audit every model in `models.json`, not just the application licence |
| Central India classifier is CC BY-NC 4.0 | Do not ship it in a redistributed build; legal review before any government use |
| Ultralytics is AGPL-3.0 | Keep it out of the core; use ONNX Runtime for inference and a separate training licence |
| MinIO is AGPL-3.0 and archived | Use SeaweedFS |
| n8n is Sustainable Use; ThingsBoard is BSL-1.1 | Reject for a system that may be shared with other departments |
| EarthRanger web can require Mapbox | Use MapLibre or omit the map in a self-hosted deployment |
| BioTrack repository has no licence | Add a code licence and a documentation licence before release |
| GBIF backbone is CC BY 4.0 | Keep attribution and a dated taxonomy snapshot |
| GPL components are usable as separate services | camtrapR, PostGIS and Timelapse stay outside the proprietary core |

**A note on "open source".** A public repository is not a licence. GitHub reports `NOASSERTION` for projects with custom terms (n8n, Authentik, Metabase, GDAL, MapLibre, FFmpeg, Mosquitto). Each needs a human read. The register records the licence actually found, not the label on the project page.

## 5. Tested integration results

The harness is [run_poc.py](assets/phase-15/poc/run_poc.py), with pinned dependencies in [requirements.txt](assets/phase-15/poc/requirements.txt). It was run locally on Python 3.13 and in GitHub Actions on Python 3.12. Raw output is [poc-results.csv](assets/phase-15/poc-results.csv).

| Test | Result | What it proves, and what it does not |
| --- | --- | --- |
| P1 Camtrap DP 1.0.2 validation | Pass | The official example validates against the profile; a broken control is rejected. Remote schema references must be bundled for offline use. |
| P2 Apprise parsing | Pass | Four local and external notification schemes parse. Nothing was sent; delivery is untested. |
| P3 SQLite WAL resume | Pass | Interrupted import resumes and duplicate files are skipped by hash. Power-loss behaviour was not tested. |
| P4 ONNX CPU inference | Pass | A synthetic graph runs on CPU at sub-millisecond scale with about 133 MB peak RSS. This is not a wildlife model or an accuracy result. |
| P5 Licence gate | Pass | 49 components pass, 10 need review, 3 are blocked and 2 are custom builds. The policy is a screening aid, not legal advice. |
| P6 FFmpeg frame extraction | Pass in CI | A synthetic clip is decoded to four JPEG frames. Camera codecs and corrupt files are untested. |

**What this changes.** The integration plumbing is not the risk. The risks are model accuracy on Western Ghats species, the legal status of non-permissive weights, and the organisational handoff to a duty officer. The roadmap puts those first, not the web framework.

## 6. Proposed architecture

![Proposed self-hosted architecture and component reuse](assets/phase-15/architecture.svg)

*Figure 2. Green components are reused, blue are self-hosted, amber are modified, red are built and grey are optional. No arrow requires a government portal or a hosted third-party API.*

**Data path.** A card or a connected camera enters at the edge. AddaxAI or a small importer writes a local SQLite journal and a Camtrap DP package. Media goes to SeaweedFS; records go to PostgreSQL with PostGIS. MegaDetector and SpeciesNet run in an ONNX or PyTorch worker. Review writes a corrected assertion without deleting the prediction. Analytics reads a frozen snapshot. Alerts are queued locally and released through Apprise. Keycloak and Casbin enforce the three tiers. FastAPI serves the internal API; Leaflet renders maps.

**What is reused, modified and built.**

| Layer | Reuse | Self-host | Modify | Build |
| --- | --- | --- | --- | --- |
| Camera | AddaxAI, SQLite, FFmpeg, OpenCV | MediaMTX, Frigate, tusd, SeaweedFS | — | Import adapter |
| AI | MegaDetector, SpeciesNet, ONNX Runtime | CVAT | SpeciesNet geofence and taxonomy | Kerala evaluation set |
| Analytics | Camtrap DP, camtrapR, camtrapdp, scikit-bio, statsmodels, Plotly, Leaflet, H3, GBIF | PostGIS | camtrapR wrapper | Effort-aware RAI, review workflow, exports |
| Alerts | Apprise | Gotify | — | Queue, acknowledgement, escalation |
| Platform | FastAPI, SQLAlchemy, Pydantic, Casbin, frictionless, OpenCV | Keycloak, PostgreSQL | Privacy masking | Three-tier access, sensitive-location policy |

**Why this combination.** It uses permissive licences for everything that must ship, keeps GPL and AGPL at process boundaries, and avoids a mandatory hosted service. It also keeps each piece replaceable: SeaweedFS instead of MinIO, MapLibre instead of Mapbox, ONNX Runtime instead of Ultralytics.

## 7. Implementation roadmap

![Dependency order for the first release](assets/phase-15/roadmap.svg)

*Figure 3. Milestones and dependencies. The full acceptance measures are in the [integration plan](phase-15-integration.md).*

| Milestone | Scope | Reuse | Duration |
| --- | --- | --- | --- |
| M0 Licence and standards gate | Pin licences, add a repository licence, legal review of AGPL and CC BY-NC, freeze Camtrap DP 1.0.2 | Camtrap DP | 1–2 weeks |
| M1 Offline import | SQLite journal, duplicate and resume, AddaxAI export adapter, package validation | AddaxAI, SQLite, frictionless | 2–4 weeks |
| M2 AI baseline | MegaDetector and SpeciesNet on CPU, blank filtering, thresholds, Kerala test set | MegaDetector, SpeciesNet, ONNX Runtime, CVAT | 4–8 weeks |
| M3 Storage and API | PostgreSQL and PostGIS, SeaweedFS, FastAPI, review and correction | PostgreSQL, PostGIS, SeaweedFS, FastAPI | 6–10 weeks |
| M4 Analytics and exports | Effort, RAI, richness, diversity, diel summaries, Camtrap DP export | camtrapR, scikit-bio, statsmodels, Plotly | 10–14 weeks |
| M5 Alerts and incidents | Local queue, Apprise, Gotify, acknowledgement, escalation, test recipients | Apprise, Gotify | 12–16 weeks |
| M6 Three-tier web and pilot | Keycloak, Casbin, admin/researcher/public views, masking, audit | Keycloak, Casbin, Leaflet | 14–20 weeks |

**Hardware.** A CPU-only mini PC with 8 cores and 16 GB RAM is enough for a single-site pilot; GPU is optional and should be justified by measured throughput. Storage must be sized from the actual capture rate, not a guessed figure. Offline map tiles and model weights must be prepared before field deployment.

**Order matters.** M0 is not optional. A pilot built on a CC BY-NC model or an AGPL library may have to be rebuilt after legal review. M1 and M2 can run in parallel once the data contract is frozen.

## 8. Unavoidable external dependencies

| Dependency | Why it is external | Local alternative |
| --- | --- | --- |
| SMS delivery | Mobile network | Local GSM modem or approved SMS provider; queue and audit locally |
| Telegram or WhatsApp | Internet and a third-party account | In-app notification and Gotify over local Wi-Fi; SMS as fallback |
| Map tiles | Tile service | Bundle an offline OSM or MapLibre package with attribution |
| Model downloads | One-time weight download | Vendor-supplied offline media with checksums |
| Time | NTP or GPS | GPS time on cameras; record clock uncertainty and correct on import |
| App distribution | App store | Direct APK for departmental devices |

The core must start and process a card with none of these available. That is the test in M1.

## 9. Remaining evidence

- MegaDetector and SpeciesNet recall, precision and throughput on Kerala footage, including night and small species.
- AddaxAI export fidelity for corrections, unknown species, duplicate cards and effort.
- PostGIS, Keycloak and Casbin integration effort on the target hardware.
- Legal review of CC BY-NC weights, AGPL components and GPL process boundaries.
- A written API or data-sharing position from KFD for HAWK, WildWatch and REACH.
- A real duty-officer acknowledgement test with test recipients.

## 10. Decision restated

Reuse the permissive core and build the Kerala layer. The evidence is strong that the infrastructure and the baseline models can be downloaded, modified and self-hosted (V/T). The evidence is weak that any Kerala system can be reused as code (U), and the closest regional model has a non-commercial licence (V). The decision would be overturned if a legal review permits CC BY-NC or AGPL use, or if a Kerala department grants a source licence with redistribution rights. Until then, BioTrack should ship a self-hosted, permissively licensed core and treat Kerala systems as optional organisational integrations.

# Phase 11 · System architecture and technology stack

[Decision tests and data contracts](phase-11-protocol.md) · [Sources and calculations](phase-11-methods.md) · [Project scope](../../CORE.md)

**Decision** — Keep one authoritative project database, a private media store and separate processes for survey processing and urgent work. Give each field installation a local capture journal. An authorized connected camera can submit a time-limited candidate for review; an authorized duty officer may separately record a verified current manual report. An SD card, a correction and a model rerun can never initiate dispatch.

Start by testing whether existing tools can provide capture and review. Build the smallest missing integration around deployment history, approved incident handling and auditable ecological results. The stack below is a candidate to benchmark. No procurement, software implementation, performance claim or stack commitment follows from this review.

## 1. What to reuse and what to own

[Phase 4](phase-4-competitors.md) identified AddaxAI Desktop and Connect as close alternatives. The [desktop description](https://addaxdatascience.com/addaxai/) confirms local use after installation. The [Connect import guide](https://connect.addaxai.com/upload-sd-card/) explicitly separates bulk uploads from species alerts and describes resuming missing files. This is a useful baseline for a monsoon survey followed by a delayed card collection. Check [camera compatibility](https://connect.addaxai.com/camera-requirements/) before assuming an integration exists.

|Option|Best fit|Deciding experiment|
|---|---|---|
|Existing desktop and Connect tools with approved exports, possible EarthRanger handoff|Teams already operating those systems|Round-trip one corrected burst, unknown species, downtime, duplicate SD copy and acknowledged incident. Keep the tools if identifiers, permissions and revisions survive and staff can reconcile without duplicate entry.|
|Central web application with cloud-only processing|Reliable media uplink and centrally managed sites|Disconnect for a full collection cycle. Reject as the sole system if local review, capture or timely action depends on the unavailable link.|
|Modular application with offline clients and independent workers|Mixed survey cards and powered fringe posts sharing one research record|Run the [failure cases](assets/phase-11/failure-cases.csv). This is the preferred custom design if integration leaves gaps.|
|Independent services with event streaming and per-service databases|Multiple independently operated consumers, repeated historical replay or mandated isolation|Require measured contention, separate ownership and a tested cross-service recovery procedure. A second source of incident state creates reconciliation work.|

Preserve the organization's existing response channel during any trial. If an external system owns incidents, BioTrack should record its reference and synchronize statuses under one agreed owner. Never let two platforms independently page the same team.

## 2. Reference design

```mermaid
flowchart TB
  subgraph Field["Field or survey office"]
    SD["Card import and offline review"] --> J["Local files and SQLite journal"]
    C["Connected camera"] --> G["Authorized gateway"]
    G --> J
  end
  J -->|Manifest and resumable media| A["Archive intake"]
  J -->|Gateway-authenticated candidate only| L["Live intake"]
  A --> D[("PostgreSQL and PostGIS")]
  A --> O[("Private media store")]
  L --> D
  M["Authorized duty officer · verified current report"] -->|Audited manual intake| D
  D --> B["Survey workers"]
  O --> B
  B --> R["Review and revision API"]
  R --> D
  D --> P["Reserved live workers"]
  P --> H["Policy and duty review"]
  H --> T["Approved release and outbox"]
  T --> X["Dispatcher with expiry check"]
  X --> Y["Test channels"]
  D --> V["Restricted views and approved snapshots"]
  V --> U["Dashboard, maps and exports"]
```

*Figure 1. Proposed process boundaries. Both paths write evidence to the same database. Only authenticated live intake can create a camera-derived eligible candidate; separately authorized manual intake records verified current evidence. The database enforces that distinction through separate write permissions and relationships. Arrows show the primary flow. The live journal retains pending envelopes through outages.*

**One application, several process types.** Keep deployments, media, inference, review, surveys, spatial rules and incidents in separate modules with explicit write interfaces and shared migrations. Run the API, survey workers, live workers and dispatcher separately. Only the dispatcher receives provider credentials. Only approved releases can enter its queue. Restrict database connections per pool, reserve compute and uplink for live traffic and cap concurrent exports. Separate queues on a shared saturated GPU still compete. Measure that bottleneck under simultaneous loads.

**Deployment choices.** A survey office can process cards and export a signed-off bundle offline. A connected post journals events, runs a small detector if justified by [Phase 10](phase-10-edge.md), then sends metadata before optional previews. A central installation can run in an approved data centre or managed environment. During partition the gateway shows local status and records the gap. Remote acknowledgement remains unknown. Use the approved local fallback from [Phase 9](phase-9-protocol.md). Never promote an isolated replica to a second incident authority by default.

## 3. Candidate technology stack

Evidence keys in parentheses refer to the [source register](assets/phase-11/sources.csv). Technology choices in the table are design proposals.

|Layer|First candidate|Alternative and decision trigger|
|---|---|---|
|Field software|Python importer or gateway agent, local filesystem and SQLite WAL with synchronous FULL (wal, sync)|A sealed desktop package or existing AddaxAI workflow for card-only stations. SQLite WAL permits one writer at a time and expects local shared memory. Use one writer per device and test actual power loss.|
|API and review|FastAPI, Pydantic, SQLAlchemy and Alembic for typed endpoints and explicit schema migration|Django with GeoDjango (django) if built-in administration and model forms shorten the review workflow. Compare one correction and map query in each. Avoid two competing ORM migration histories.|
|Durable work|PostgreSQL job rows and a transactional outbox, dedicated worker processes (pg, outbox)|Celery with a supported broker if measured scheduling, routing or worker management demands it. Late acknowledgements still require idempotent tasks (celery). FastAPI background callbacks are unsuitable for durable heavy inference (fast).|
|Database|PostgreSQL 17 or 18 with a supported PostGIS build, GiST indexes and ordinary relational history|16 remains an option for managed compatibility. Published support ends November 2028 for 16, November 2029 for 17 and November 2030 for 18 (version). Confirm extension and restore support before pinning. Add time partitioning or TimescaleDB only after representative telemetry queries justify it.|
|Media|Private object storage with checked multipart uploads, local originals until verification (s3)|A backed-up local volume behind the same interface for a single disconnected office. Test conditional writes, version lookup and cleanup on the actual supplier. A compatible API alone leaves behaviour uncertain.|
|Transport|HTTPS for receipts, small events and batch manifests. Use tus for interrupted office uploads or direct multipart for large objects (tus, s3)|MQTT for devices with a proven broker requirement (mqtt). Preserve application receipts and expiry through either path. Avoid operating two resumable protocols on the same route.|
|Inference|Python worker, native model baseline, ONNX Runtime comparison on CPU or accelerator (ort)|Target-specific engine when measured deadlines require it. Record provider fallback, preprocessing, model digest and precision. Keep detector, burst tracker and regional classifier replaceable.|
|Web and GIS|React, TypeScript and Leaflet GeoJSON layers (leaf), with precomputed summaries and accessible tables|MapLibre and server vector tiles if bounded viewport payloads fail on target devices. Use an approved offline map package. Public OSM standard tile servers prohibit offline bulk fetching (tiles).|
|Operations|Containerized central services on one managed host for a shadow pilot, supervised field agents, structured logs and OpenTelemetry (otel)|Move workers to separate machines when contention or isolation requires it. A single host is a failure domain. Require tested standby or a formally accepted fallback before depending on it for response.|

**Keep licensing on the critical path.** The [Ultralytics terms](https://www.ultralytics.com/license) distinguish AGPL and enterprise paths. Inventory code, weights, training data, codecs, device SDKs, map layers, fonts and exported derivatives separately. Confirm the intended distribution, network use and sharing permissions with the owners before selection. A conversion to ONNX cannot settle rights. See [dataset access](phase-3-datasets.md), [detection benchmark](phase-5-benchmark.md) and [classification trial](phase-6-trial.md).

## 4. The records behind the dashboard

|Module|Authoritative records|Derived output and rule|
|---|---|---|
|Deployment and health|Camera, placement revision, effective interval, clock calibration, maintenance, downtime, telemetry|Show last exposure, last successful processing and last contact separately. A heartbeat alone cannot establish survey effort.|
|Evidence and review|Capture, original and derivative references, tracks, inference run, reviewed assertion and supersession|Gallery and bounding-box editor show source, confidence and review status. Corrections preserve the earlier prediction. Unknown is a valid result.|
|Species catalogue|Stable taxon identifier, taxonomy version, scientific, English and Malayalam names, source and conservation assessment date|Link approved sightings through the taxon ID. Flag splits and synonyms when rerunning trends. Keep text and image permissions.|
|Survey analysis|Survey membership, active intervals, encounter rule and approved observation snapshot|Compute RAI, richness, diversity, accumulation, diel and seasonal summaries from one frozen snapshot. Include sampling effort, filters, units and exclusions.|
|Spatial policy|Versioned deployment point, uncertainty, jurisdiction, buffer geometry and effective dates|Map playback uses historical positions. Corridors remain hypotheses. Separate restricted operational views from shared summaries.|
|Incident handling|Candidate, exposure, assessment, release revision, attempt, acknowledgement and closure|Risk factors include species, group size, proximity and local policy. Translate approved templates and preserve decision reasons.|
|Settings and exports|Versioned thresholds, recipients, retention policy, export manifest and audit records|Validate Camtrap DP tables, spreadsheet and spatial exports separately. Public outputs must pass the same disclosure checks as maps.|

### A single crossing through the system

A gateway records three elephants in one burst. The first envelope creates a candidate and a stable capture identity. A lost receipt causes a retry with the same identity. A second frame adds evidence to the open exposure. A late SD copy adds higher-resolution media after reconciliation. The reviewer revises the count to three. A track ID has meaning only inside its sequence. The survey can count one independent encounter under its declared rule. The response record can contain several updates and one approved initial release. A later change in the survey interval can change the ecological result without sending another warning.

For a hypothetical 40 active trap-nights after excluding downtime and one qualifying encounter using a declared 30-minute interval, the rate is 2.5 encounters per 100 active trap-nights. This worked example illustrates accounting only. Kerala deployment rules must be set by the survey team under [Phase 7](phase-7-protocol.md).

## 5. How large could the workload become?

[Phase 10](assets/phase-10/load.csv) assumed three 0.6 MB stills per trigger. At 50 cameras and 500 triggers per camera-day, that is **45 GB/day** or **1.35 TB per 30 days** before redundancy. A 30 kB preview for 10% of triggers is 75 MB/day. This reduction changes what can be verified remotely. Retain originals and audit a sample of rejected media where permitted.

|Cameras × triggers/day each|Originals GB/day|Mean continuous uplink Mb/s for originals|Time to catch up after 12 h processing outage at 2 triggers/s|
|---|---:|---:|---:|
|10 × 500|9|0.83|0.36 h|
|50 × 500|45|4.17|2.03 h|
|50 × 2,000|180|16.67|16.48 h|
|200 × 2,000|720|66.67|Backlog grows|

*Illustrative aggregate workload. [Nine cases](assets/phase-11/capacity.csv) and [equations](phase-11-methods.md). The service rate is assumed. A single monthly card dump can overwhelm a system that easily handles its daily mean.*

The [Phase 9 synthetic link replay](assets/phase-9/scenarios.csv) at 32 kb/s, no outage and a 120 s deadline admitted 60 useful metadata transfers versus zero useful FIFO full images. That replay measures simulated arrival only. Reserve capacity for the complete chain, including the people reviewing evidence. Measure time to first useful image when metadata alone is insufficient.

Estimate monthly cost from retained GB-months by storage class, version history, backup copies, transfer, requests, compute hours, review minutes, connectivity, support and field visits. At the 50 × 500 case, retaining two complete copies for 90 days requires 8.1 TB before versions or previews. Obtain local quotes and verify retention authority before projecting cost. Track cost per active camera-day and per timely reviewed incident separately.

## 6. Decision sequence

1. Run the [reuse trial](phase-4-trial.md). Document the first required field, action or safeguard that cannot round-trip.
2. Prove archive import, interrupted resume, offline review, map redaction and a reproducible export with synthetic fixtures. Disable external delivery.
3. Add an isolated live route and run [failure and recovery tests](phase-11-protocol.md) while importing a large survey. Compare deadline misses and operator workload with the existing process.
4. Only then choose the hosting boundary, worker system and model runtime. Require field evidence and duty-owner approval before any production alerting.

**Updated product scope (29 December 2026).** [CORE.md](../../CORE.md#users-access-and-deployment) now includes the Forest Department admin, approved researcher and public/student access levels (anonymous published browsing and limited self-registration) in the first release. Use one authoritative backend with server-enforced scoped authorization and distinct admin, researcher and public interfaces. Serve public educational aggregates from disclosure-reviewed published snapshots; serve approved researchers only permitted research records and exports, with scoped historical import/review/correction and approved redacted historical incident context. Store optional REACH permit references without a mandatory external dependency. Keep raw media, live camera operations, precise sensitive coordinates and incident/dispatch endpoints restricted. The manual warning path is a separate authenticated duty-officer intake for independently verified current evidence; it must satisfy the same release and delivery safeguards as automatic live-camera warnings. Archive, correction and model rerun paths remain ineligible. No hosting provider, implementation, permission grant or field validation is implied by this scope decision.

# Phase 15 · Proposed integration and implementation plan

[Study](phase-15-reuse.md) · [Evidence and methods](phase-15-methods.md) · [Component register](assets/phase-15/components.csv)

**This procedure is proposed, not executed.** No production application was built, no camera was connected and no alert was sent. It converts the reuse decision into milestones that can be tested in order. Real footage, coordinates, recipient numbers and credentials stay out of public artifacts.

## Roles

| Role | Responsibility | Independence |
| --- | --- | --- |
| Project owner | Scope, data-sharing agreements, release approval | Must not approve their own licence exceptions |
| Lead developer | Architecture, integration, tests | Can propose but not sign off legal terms |
| Field reviewer | Card import, corrections, effort rules | Must not be the only person testing their own workflow |
| Licence reviewer | Model weights, code, data and distribution terms | Separate from the developer; written opinion |
| KFD liaison | Permit, API access, pilot site, duty-officer procedure | Department representative |
| Security reviewer | Identity, access tiers, sensitive locations, audit | Independent of the web developer |

## Milestones

### M0 · Licence and standards gate (1–2 weeks)

**Actions.** Resolve every component in [components.csv](assets/phase-15/components.csv) to a licence and a distribution decision. Add a code licence and a documentation licence to the BioTrack repository. Freeze Camtrap DP 1.0.2. Obtain a written opinion on CC BY-NC weights, AGPL components, GPL process boundaries and the Mapbox dependency in EarthRanger.

**Output.** Signed licence register, repository `LICENSE`, frozen schema and a list of approved components.

**Acceptance.** 100% of core components have a resolved licence; zero blocked licences in the core; the repository is no longer `NONE` on GitHub.

**Stop.** A core component has no licence or a non-commercial restriction that cannot be resolved. Replace it before production implementation or distribution. Isolated research tests using already permitted components may proceed without an unresolved dependency. See [readiness checklist](phase-15-readiness.md).

### M1 · Offline import and exchange (2–4 weeks)

**Actions.** Build the SQLite WAL journal, the AddaxAI export adapter and the Camtrap DP validator. Import a complete synthetic card with stills, video, blanks, a corrupt file and a duplicate. Interrupt and resume.

**Output.** An offline importer that writes a valid package and a rejection log.

**Acceptance.** 1,000 files imported with 0 unexplained losses; 100% of duplicates detected by SHA-256; a resumed import reaches the same final count as an uninterrupted one; 100 exported records re-import with identifiers, corrections and effort intact; the package validates against the Camtrap DP profile.

**Stop.** Any file loss, identifier change or correction loss. Do not proceed to analytics on an unstable record.

### M2 · AI baseline (4–8 weeks)

**Actions.** Run MegaDetector and SpeciesNet on a permitted labelled Kerala test set; follow the [readiness checklist](phase-15-readiness.md) and the Phase 3, 5 and 6 protocols. Freeze weights, thresholds and preprocessing. Record blank filtering, animal recall, species top-1 and top-3, night performance and throughput. Compare a CPU-only host with an optional GPU.

**Output.** A benchmark table with denominators, intervals and hardware.

**Acceptance.** Report on at least 500 independently labelled images from at least three sites; blank false-positive rate and animal recall with confidence intervals; median and tail latency per 1,000 images; a documented unknown-species policy.

**Stop.** If recall or blank filtering is unacceptable, do not tune on the test set. Collect more labelled data or change the model.

### M3 · Storage, API and review (6–10 weeks)

**Actions.** Deploy PostgreSQL with PostGIS, SeaweedFS, FastAPI and the review workflow. Keep originals until checksums verify. Record every correction as a new assertion.

**Output.** A working review API and a private media store.

**Acceptance.** Restore from backup on a clean host; 100% of media checksums match; a corrected label preserves the original prediction; two reviewers can work without overwriting each other.

**Stop.** Any silent overwrite or unverifiable media. Fix before a pilot.

### M4 · Analytics and exports (10–14 weeks)

**Actions.** Implement effort, RAI, richness, diversity and diel summaries from a frozen snapshot. Add camtrapR as a separate service for cross-checks. Export Camtrap DP with a restricted audit supplement.

**Output.** Reproducible analysis outputs and an export.

**Acceptance.** Recompute a worked example and match the published result; report the encounter interval and active camera-trap nights with every RAI; export and re-import without losing fields; mark any field that exists only in the audit supplement.

**Stop.** If effort cannot be reconstructed, do not publish an RAI.

### M5 · Alerts and acknowledgement (12–16 weeks)

**Actions.** Build automatic policy-authorized and manual duty-officer warning paths using a common local alert queue, deduplication, cooldown, acknowledgement and escalation. Use Apprise and a self-hosted Gotify instance. Use test recipients only.

**Output.** An alert log with queue, release and acknowledgement times.

**Acceptance.** At least 20 simulated events across quiet, busy and disconnected periods; 100% of eligible events have a queue record; duplicates suppressed; median and tail release delay reported; acknowledgement and escalation recorded; no alert from an SD-card or corrected import.

**Stop.** Any alert without a queue record, or any path that can dispatch from a stale import.

### M6 · Three-tier web and shadow pilot (14–20 weeks)

**Actions.** Configure Keycloak and Casbin for administrator, approved researcher and student/public, including limited public self-registration, local researcher approval with optional REACH reference, scoped historical import/review/correction and redacted historical project incident context. Test denials for live operations, warning dispatch, unapproved projects and privilege escalation. Apply sensitive-species masking. Run a shadow pilot beside the existing process, with no live dispatch.

**Output.** A role-tested interface and a pilot report.

**Acceptance.** Role tests pass for every capability; precise coordinates are absent from public views and exports; every access is logged; a researcher sees only approved projects; a public user sees only coarsened aggregates.

**Stop.** Any coordinate leak, role bypass or missing audit entry. Suspend the pilot until fixed.

## Dependency order

```text
M0 licence/standards
 ├─> M1 offline import ─> M3 storage/API ─> M4 analytics ─> M6 web/pilot
 └─> M2 AI baseline ────┘                    │
                              M5 alerts ────┘
```

M1 and M2 can run in parallel after M0. M5 depends on M3 because the alert queue needs a durable incident record. M6 depends on M4 and M5.

## Hardware

| Item | Minimum for a single-site pilot | Why |
| --- | --- | --- |
| CPU | 8 cores | Import, ONNX inference and database on one host |
| RAM | 16 GB | Detector and classifier workers plus PostgreSQL |
| Disk | Sized from measured capture rate | Media dominates; do not guess |
| GPU | Optional | Justify with M2 throughput, not procurement habit |
| Network | Optional store-and-forward | Core must work offline |
| Power | UPS | Prevent WAL and media corruption |

## Licence risks to track

| Risk | Mitigation |
| --- | --- |
| CC BY-NC regional model | Do not ship; legal opinion first; keep SpeciesNet as default |
| AGPL library embedded in a service | Replace or isolate; obtain enterprise licence if unavoidable |
| GPL tool modified and distributed | Publish the modification or keep it internal |
| Model weights change licence | Store the model card and checksum with each weight file |
| Mapbox token in EarthRanger web | Use MapLibre or omit the map |
| BioTrack has no repository licence | Add one in M0 |
| Government use counted as commercial | Written opinion before any CC BY-NC use |

## Rollback

Keep the existing paper and WildWatch process running throughout the pilot. If any stop condition fires, disable the new path, retain the local records and return to the existing process. Never let two systems independently page the same team.

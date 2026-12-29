# Phase 15 · Implementation readiness and unresolved gates

[Reuse study](phase-15-reuse.md) · [Evidence](phase-15-methods.md) · [Implementation plan](phase-15-integration.md) · [Status](STATUS.md)

**Proposed checklist — not a test result or legal opinion.** The detailed Kerala research and product access decisions are restored/reconciled; the following gates need evidence before a production pilot. Previously passed component tests do not validate wildlife accuracy or authorize software distribution.

## 1. Candidate software and licensing

| Candidate or issue | Decision now | Evidence needed to promote |
| --- | --- | --- |
| MegaDetector v5a + ONNX Runtime | Candidate; evaluate only after recording exact code and weight licence and checksum | Official licence for precise downloaded model artifact, conversion/runtime dependencies, attribution and test results |
| SpeciesNet 4.0.2a | Candidate; same separate code/weight/data audit | Official pinned weight terms, model card and attribution, benchmark |
| Central India IND-ADS-v1 (CC BY-NC) | Deferred; not a core dependency | Written permission or appropriate licence review for intended use and distribution |
| Ultralytics, AGPL/other restricted or unknown components | Excluded from default core; no presumed exception | Approved compatible replacement or explicit authorized decision |
| PostGIS, FFmpeg, camtrapR and other GPL/LGPL-related candidates | Review exact versions, build options and separately deployed boundaries | Applicable obligations, notice, source/distribution obligations documented; no assumption that isolation automatically eliminates them |
| Other candidates in the component register | Provisional pending version-pinned evidence | Licence text and attribution for code, weights, media, maps, data, dependencies and container images |
| BioTrack repository | No licence selected by owner | Owner decision on code and documentation licensing; add exact licence only after approval |

Maintain a versioned manifest of each downloaded component, version, source URL, licence text, checksum, required notices and permitted distribution. Do not bundle unlicensed or restricted artifacts. Verify transitive dependencies and container/image terms before distribution; seek legal review where terms are ambiguous. A GitHub licence badge is not sufficient.

## 2. AI validation

Phase 3 did **not** establish access to a downloadable, representative Kerala camera-trap archive with labels, blanks, infrared captures, deployment details and consecutive trigger groups. Reuse [acquisition protocol](phase-3-acquisition.md), [detector benchmark](phase-5-benchmark.md) and [species trial](phase-6-trial.md).

| Step | Evidence and acceptance |
| --- | --- |
| Acquire approved dataset | Verify rights for processing, test environment and aggregate results; use opaque site and burst IDs, no sensitive originals in public CI. |
| Prepare independent reference | Keep held-out whole sites and periods, ensure duplicate families stay together; record blanks, animals, unknown, daytime/IR, rare classes, group counts and reviewer disagreement. |
| Run baseline | Execute exact pinned MegaDetector and SpeciesNet versions on approved inputs, record hardware/runtime, thresholds, output counts and latencies. Use GitHub Actions for official builds and automated validation, with a suitably authorized private runner or sanitized approved fixtures if data must remain restricted. |
| Evaluate | Report animal recall, blank filtering misses, per-species top-1/top-3 and unknown rejection, coverage and confidence intervals; include group and night strata and throughput. No claim about population or all Kerala species from a limited sample. |
| Gate field use | Agree acceptance thresholds with duty owner before operational evaluation; preserve review of uncertain records; no live warnings until separately authorized and validated. |

Permitted non-Kerala data or simulated clips can test engineering behavior, but are not a substitute for regional field accuracy. Do not fabricate metrics.

## 3. Acceptance matrix for the reconciled access model

| Test | Expected result |
| --- | --- |
| Public user self-registers | Limited public account; no elevated access; anonymous published browsing remains allowed |
| Pending researcher uses protected route | Denied until locally approved |
| Researcher references a REACH permit | Optional reference; no mandatory external API; local approval required |
| Approved researcher imports own authorized project archive | Analysis and corrections allowed, review history preserved; dispatch impossible |
| Researcher requests own cleared past incident context | Read-only redacted summary; no operational record or exact sensitive locations |
| Researcher requests another project, live stream or warning action | Server-side denial |
| Admin submits manual or policy-eligible automatic warning | Both use same release, expiry, deduplication, recipient and audit safeguards; test delivery only |
| Revoked researcher or public account requests sensitive export | Denied; no restricted data or location leak |

## 4. Current state

- Documentary restoration and scope reconciliation: complete.
- Licence screening: performed in Phase 15; exact version/weight/distribution review and owner licence choice still open (G10).
- Actual Kerala wildlife inference: not performed; requires authorized data (G2/G3).
- No production application, real dispatch or field-validation result is claimed.

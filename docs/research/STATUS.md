# BioTrack research status and remaining needs

This register answers one question: **how far is the research actually done, and where does it still need more work?** It is the companion to the [research plan](README.md). Update it whenever a study changes. The distinction that matters most is between work that has been *reasoned about on paper* and work that has been *measured locally with cameras and people*.

## 1. Evidence states

| State | Meaning |
| --- | --- |
| **Desk** | Literature, legal or standards review. No calculation and no local data. |
| **Calculated** | A reproducible analysis on public or synthetic data. The numbers can be regenerated but say nothing about Kerala field performance. |
| **Proposed** | A protocol or trial is written but has not been executed. |
| **Field-validated** | Executed with real cameras, footage, reviewers and duty staff. |

No phase has reached **Field-validated**. Several have **Calculated** results; the rest are **Desk**. Every phase that proposes a field test is labelled **Proposed** on that test. This is expected for a pre-development dossier, but it must not be mistaken for completion.

## Product scope update — 29 December 2026

[CORE.md](../../CORE.md#users-access-and-deployment) now defines Forest Department administration, approved researcher access and public/student education, with both manual and automatic warnings restricted to authorized department operations. This is an owner-approved requirement, not a research result. The research evidence states below are unchanged. Future validation must cover registration/approval/revocation, cross-role access denials, safe publication and exports, and both warning paths including archive isolation.

## 2. Phase-by-phase status

| Phase | Decision (short) | Evidence state | Field-validated | What still needs work |
| --- | --- | --- | --- | --- |
| 0 | Scope and method defined | Desk | No | Refine the decision set with a local partner |
| 1 | Traceable survey workflow; warnings tested separately | Desk | No | Local blank rate, review time, camera placement effects |
| 2 | Replay archived elephant incidents and simulate a handoff | Desk | No | Local incident records, responder walk-through, lead-time estimate |
| 3 | Public-data experiments now; Kerala claims only from local deployment | Calculated | No | Local labelled archive; target taxonomy and status audited ([audit](phase-3-species-audit.md)) |
| 4 | Benchmark AddaxAI Desktop/Connect and Nightjar before building | Desk + Calculated | No | Hands-on round-trip of a corrected burst; India availability and terms |
| 5 | Benchmark MegaDetector versions; peak visible count; keep uncertain for review | Calculated | No | Detector run on Kerala footage; small-animal and night recall; site-held-out test |
| 6 | Assisted identification; six gap taxa manual; taxon-by-taxon upgrade gate | Calculated | No | Kerala trial per taxon; unknown-taxon false acceptance (target taxonomy audited) |
| 7 | Report verified lists and effort; hold population and corridor claims | Calculated | No | Encounter-interval and downtime sensitivity on real surveys; occupancy once repeated sampling exists |
| 8 | Detections beside effort with location uncertainty; no movement inference | Calculated | No | Real station placements, zone review with officers, spatial sampling bias |
| 9 | One supervised elephant-warning scenario; decision margin and test recipients | Calculated | No | Live delivery to test recipients; missed-deadline and false-alert workload |
| 10 | Keep existing traps; start alert trial at a powered fringe post | Calculated | No | Camera compatibility, wet-season uptime, real power and cost figures |
| 11 | Reuse first; modular app with local journals; no final stack | Calculated | No | Failure cases executed; capacity under real concurrent load |
| 12 | Survey queue and responder duty inbox; no dispatch from imports | Calculated | No | Usability sessions with reviewers and duty officers; SUS and task success |
| 13 | Synthetic records and disabled delivery until documented | Desk | No | Site permissions, purpose mapping, containment and recovery drills (DPDP dates verified) |
| 14 | Five-layer validation; gate on decision margin and held-out-site intervals | Calculated | No | Executed L1–L3 tests once code exists; L4 field acceptance |
| 15 | Reuse a permissive core; build the Kerala layer; no mandatory government or hosted API | Calculated + Tested (component) | No | MegaDetector/SpeciesNet on Kerala footage; legal review of CC BY-NC and AGPL; KFD API terms |

## 3. Cross-cutting gaps

These block whole groups of phases. They are ordered roughly by how cheaply they can be closed.

| ID | Gap | Blocks | Effort |
| --- | --- | --- | --- |
| G1 | A consenting Kerala field partner and site permissions | phases 1, 2, 5, 6, 7, 8, 9, 10, 12 | Institutional; slow |
| G2 | A Kerala labelled camera-trap dataset with effort, blanks, IR and deployment history | phases 5, 6, 7, 8 | Partner-dependent |
| G3 | Any model actually run on Kerala imagery | phases 5, 6, 14 | Needs G2 or permitted footage |
| G4 | A supervised alert trial with test recipients | phases 9, 10, 12 | Needs G1 and hardware |
| G5 | Usability testing with reviewers and duty officers | phase 12 | Needs G1 |
| G6 | Taxonomy and label currency for the 20 target species | phases 6, 7, 13 | **Resolved 29 Dec 2026** ([audit](phase-3-species-audit.md)) |
| G7 | Independent verification of the DPDP commencement Gazette and Rules | phase 13 | **Resolved 29 Dec 2026** ([Phase 13](phase-13-law.md)) |
| G8 | Camera compatibility and dated local hardware quotes | phases 10, 11 | Vendor + partner |
| G9 | Local labour, connectivity and cost figures | phases 4, 10, 11 | Partner-dependent |
| G10 | Written licence opinion for CC BY-NC weights, AGPL components and GPL process boundaries, plus a BioTrack repository licence | phases 5, 6, 9, 15 | Legal review |

### G6 — resolved 29 December 2026

[Phase 3 · Target species audit](phase-3-species-audit.md) now fixes the twenty targets to one GBIF key with an alias table. Three targets sit under a different accepted name in GBIF than in IUCN or the Indian schedule (*Nilgiritragus*/*Hemitragus*, *Urva*/*Herpestes*, *Bos gaurus*/*B. frontalis*). All twenty are protected: 18 in Schedule I and 2 in Schedule II of the 2022 schedules, and five that are globally Least Concern are still Schedule I. The CITES column is secondary and must be confirmed against Species+ before any permit decision; the Red List API returned 403 to scripts, so IUCN categories were compiled from the assessments cited in Wikidata.

### G7 — resolved 29 December 2026

[Phase 13](phase-13-law.md) now cites the official Gazette rather than a private compilation. The Act received assent on 11 August 2023 (CG-DL-E-12082023-248045); commencement is G.S.R. 843(E) and the Rules are G.S.R. 846(E), both dated 13 November 2025, in three tranches (13 November 2025, 13 November 2026, 13 May 2027). An earlier secondary compilation had conflated the commencement number with the Rules number. A draft Rule corrigendum dated 16 December 2025 is outstanding and should be checked.

### G10 — open

[Phase 15](phase-15-reuse.md) found that the closest regional classifier is CC BY-NC 4.0, that several useful components are AGPL-3.0, and that the BioTrack repository itself has no licence. A written opinion must cover government use, redistribution to another department, network use and GPL process boundaries. The [implementation gate checklist](phase-15-readiness.md) separates provisional approved candidates from blocked and review-only components. The owner must choose the repository licence and authorize any legal exception; do not add a licence on their behalf without approval. Model evaluation G2/G3 remains open until a permitted, representative local reference set is available. M0 remains the implementation and distribution gate; isolated synthetic research tests may continue under permitted terms. No production distribution or field claim is authorized.

## 4. What needs no partner and can start now

1. **Phase 3 acquisition verification** — confirm whether any catalogue entries resolve to downloadable, correctly licensed Kerala triggers (the taxonomy side is now done in the [species audit](phase-3-species-audit.md)).
2. **Phase 14 automation** — stand up the L1–L3 test harness so that when code and data exist, validation is not the bottleneck.

### Kerala-specific competitor follow-up

The [initial local solutions inventory](phase-4-kerala-solutions.md) and [restored 25-system deep dive](phase-4-kerala-deep-dive.md) are complete as desk research, including original assets, methods and source register. The access decisions have been reconciled into CORE.md. Government integrations remain optional. Remaining Phase 4 work: verify deployment status and operators; expand the Kerala project inventory; obtain authorized interfaces, licences and walkthroughs; compare research/public access and operational warning features separately; test permitted integration and document adopt/integrate/build decisions. No local system was tested and no phase evidence state changes.

## 5. Honest bottom line

The plan is **internally complete and externally unvalidated**. Fifteen phases each end in a decision and, where possible, a reproducible calculation. The two desk-only gaps that needed no partner (G6 taxonomy/status, G7 DPDP verification) are now closed. None of the research has been tested against Kerala cameras, footage, reviewers or responders. The fastest real progress is no longer another desk phase; it is securing G1, the field partner that the remaining evidence depends on.

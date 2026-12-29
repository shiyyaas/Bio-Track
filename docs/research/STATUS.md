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

## 2. Phase-by-phase status

| Phase | Decision (short) | Evidence state | Field-validated | What still needs work |
| --- | --- | --- | --- | --- |
| 0 | Scope and method defined | Desk | No | Refine the decision set with a local partner |
| 1 | Traceable survey workflow; warnings tested separately | Desk | No | Local blank rate, review time, camera placement effects |
| 2 | Replay archived elephant incidents and simulate a handoff | Desk | No | Local incident records, responder walk-through, lead-time estimate |
| 3 | Public-data experiments now; Kerala claims only from local deployment | Calculated | No | A documented Kerala labelled archive with consecutive triggers, blanks, IR and deployment logs |
| 4 | Benchmark AddaxAI Desktop/Connect and Nightjar before building | Desk + Calculated | No | Hands-on round-trip of a corrected burst; India availability and terms |
| 5 | Benchmark MegaDetector versions; peak visible count; keep uncertain for review | Calculated | No | Detector run on Kerala footage; small-animal and night recall; site-held-out test |
| 6 | Assisted identification; six gap taxa manual; taxon-by-taxon upgrade gate | Calculated | No | Kerala trial per taxon; unknown-taxon false acceptance; taxonomy currency of targets |
| 7 | Report verified lists and effort; hold population and corridor claims | Calculated | No | Encounter-interval and downtime sensitivity on real surveys; occupancy once repeated sampling exists |
| 8 | Detections beside effort with location uncertainty; no movement inference | Calculated | No | Real station placements, zone review with officers, spatial sampling bias |
| 9 | One supervised elephant-warning scenario; decision margin and test recipients | Calculated | No | Live delivery to test recipients; missed-deadline and false-alert workload |
| 10 | Keep existing traps; start alert trial at a powered fringe post | Calculated | No | Camera compatibility, wet-season uptime, real power and cost figures |
| 11 | Reuse first; modular app with local journals; no final stack | Calculated | No | Failure cases executed; capacity under real concurrent load |
| 12 | Survey queue and responder duty inbox; no dispatch from imports | Calculated | No | Usability sessions with reviewers and duty officers; SUS and task success |
| 13 | Synthetic records and disabled delivery until documented | Desk | No | Site permissions, purpose mapping, containment and recovery drills; DPDP commencement verification |
| 14 | Five-layer validation; gate on decision margin and held-out-site intervals | Calculated | No | Executed L1–L3 tests once code exists; L4 field acceptance |

## 3. Cross-cutting gaps

These block whole groups of phases. They are ordered roughly by how cheaply they can be closed.

| ID | Gap | Blocks | Effort |
| --- | --- | --- | --- |
| G1 | A consenting Kerala field partner and site permissions | phases 1, 2, 5, 6, 7, 8, 9, 10, 12 | Institutional; slow |
| G2 | A Kerala labelled camera-trap dataset with effort, blanks, IR and deployment history | phases 5, 6, 7, 8 | Partner-dependent |
| G3 | Any model actually run on Kerala imagery | phases 5, 6, 14 | Needs G2 or permitted footage |
| G4 | A supervised alert trial with test recipients | phases 9, 10, 12 | Needs G1 and hardware |
| G5 | Usability testing with reviewers and duty officers | phase 12 | Needs G1 |
| G6 | Taxonomy and label currency for the 20 target species | phases 6, 7, 13 | **Desk-only, unblocked** |
| G7 | Independent verification of the DPDP commencement Gazette and Rules | phase 13 | **Desk-only, unblocked** |
| G8 | Camera compatibility and dated local hardware quotes | phases 10, 11 | Vendor + partner |
| G9 | Local labour, connectivity and cost figures | phases 4, 10, 11 | Partner-dependent |

### G6 in more detail

The twenty targets in [Phase 3](assets/phase-3/coverage.csv) and [Phase 6](assets/phase-6/coverage.csv) are a project selection, not an audited inventory. A quick check of the GBIF backbone already shows three of them under a different accepted name — *Nilgiritragus hylocrius* resolves to *Hemitragus hylocrius*, *Urva vitticollis* to *Herpestes vitticollis*, and *Bos gaurus* to *Bos frontalis gaurus* — which is the kind of mismatch that silently splits or merges the Phase 3 record counts and drops a species from a classifier's label set. An authoritative taxonomy, conservation-status and legal-schedule audit of the twenty targets is desk work that needs no permissions and should be done before any Kerala model trial.

### G7 in more detail

[Phase 13](phase-13-law.md) states plainly that the DPDP commencement timeline came from a secondary compilation and that the official Gazette could not be verified. That is desk work and should be closed before any real processing.

## 4. What needs no partner and can start now

1. **G6** — species taxonomy, conservation status and legal schedule for the twenty targets.
2. **G7** — verify the DPDP Gazette, Rules and transition provisions.
3. **Phase 3 acquisition verification** — confirm whether any catalogue entries resolve to downloadable, correctly licensed Kerala triggers.
4. **Phase 14 automation** — stand up the L1–L3 test harness so that when code and data exist, validation is not the bottleneck.

## 5. Honest bottom line

The plan is **internally complete and externally unvalidated**. Fourteen phases each end in a decision and, where possible, a reproducible calculation. None has been tested against Kerala cameras, footage, reviewers or responders. The fastest real progress is not another desk phase; it is closing the two unblocked desk gaps (G6, G7) and securing G1, the field partner that the remaining evidence depends on.

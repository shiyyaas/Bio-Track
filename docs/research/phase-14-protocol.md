# Phase 14 · Validation protocol

[Study](phase-14-testing.md) · [Evidence](phase-14-methods.md) · [Acceptance matrix](assets/phase-14/validation-matrix.csv) · [Project scope](../../CORE.md)

**Proposed procedure for an institution to adapt.** Agree roles, acceptance limits and data handling before opening any evaluation set. Run automated layers in continuous integration and field layers only with consenting people and test recipients. Keep normal survey practice and normal response arrangements running throughout. Nothing here is approved for operational use.

## 1. Roles and independence

| Role | Responsibility | Independence requirement |
| --- | --- | --- |
| Test owner | Owns the procedure, the locked sets and the report | Not the model author |
| Labeller | Supplies expert labels used as reference | Blind to model output for the locked set |
| Adjudicator | Resolves label disagreements and disagreements about a decision | Separate from the labeller where staff allow |
| Duty operator | Runs the alert evaluation and owns incidents | Real authorized duty holder or approved stand-in |
| Data steward | Controls access, retention, disclosure and deletion | Reports to the accountable institution |

A person may hold more than one role in a small team, but the labeller of a locked set must not see the model's predictions for it. Record who did what and when.

## 2. Environments

| Environment | Purpose | Contains |
| --- | --- | --- |
| CI | every commit | synthetic fixtures, unit and integration tests, schema validation |
| Offline evaluation bench | model and method evaluation | locked, versioned, site-held-out sets; no production credentials |
| Shadow pilot | field acceptance without authority | real cameras and people, delivery disabled or test recipients only |
| Supervised pilot | agreed limited live use | one site, one operator, an approved fallback |

Never move production credentials or real incident addresses into CI or the offline bench. Never let archive or SD-card replay enter the live path; the [Phase 9 protocol](phase-9-protocol.md) already makes that a stop condition.

## 3. Test design

Follow [ISO/IEC/IEEE 29119-4](https://committee.iso.org/sites/jtc1sc7/home/projects/flagship-standards/isoiecieee-29119-series.html) technique families rather than ad-hoc cases. For each capability:

- **Equivalence partitioning.** Split inputs into classes that should behave alike: day/infrared/monsoon; single still/burst/clip; blank/animal/person/vehicle; verified/unverified/stale; above/inside/below a buffer.
- **Boundary values.** Test the encounter-interval boundary (for example exactly 30 minutes versus one second longer), the expiry boundary, zero-active-night returns, empty bursts and a missing timestamp.
- **Decision tables.** Enumerate the alert decision as species group × zone × freshness × authorization × recipient, and require a defined outcome for every row including the unknown cells.
- **State transition.** Drive an incident through open → acknowledge → escalate → resolve, and separately through stale → suppressed and corrected → reopened, forcing restarts mid-transition.

Each case names the expected result, the layer, and the evidence it produces. Documented cases and results are the Phase 14 analogue of the [Phase 9 replay cases](assets/phase-2/replay.csv).

## 4. Sequence of gates

A capability advances only when the earlier gate passes. Do not trade a failed lower gate for a promising higher one.

1. **Spec gate (L1).** Unit tests pass on the effort arithmetic, dedup keys, expiry check, schema validation and risk rules. Failure stops the pipeline.
2. **Contract gate (L2).** Integration tests round-trip a corrected burst through import, observation, export and reimport; the [Camtrap DP](https://camtrap-dp.tdwg.org/) schema validates. Failure stops the pipeline.
3. **Model gate (L3).** On a locked, site-held-out set, each promoted capability reports recall, precision and the unknown column per taxon and capture mode, with clustered intervals. The label gaps from [Phase 6](phase-6-identification.md) remain manual unless cleared.
4. **Decision gate (L4).** In a shadow or supervised pilot, the decision margin is positive for the agreed exposures and the false-alert workload is within the agreed limit. Survey acceptance and response acceptance are assessed separately.
5. **Monitoring gate (L5).** Drift, label loss, queue age and missed-heartbeat are observed on a schedule, with a defined response to each alarm.

## 5. Statistical plan

State these before collecting data, and write them into the test report:

- **Unit of analysis.** Define separately for images, bursts, encounters, incidents and camera-nights. Never mix denominators across a single ratio.
- **Precision target.** Fix the desired 95% interval half-width per metric and derive the trial count from [sample-size.csv](assets/phase-14/sample-size.csv). Use the conservative p≈0.5 column when the expected value is uncertain.
- **Intervals.** Use Wilson intervals for proportions; use clustered or block resampling by station and visit for camera-trap data, because frames are correlated.
- **Comparisons.** Compare detector or model versions on the *same* triggers with a paired test (McNemar for matched decisions) and report the disagreements, not just the pooled totals. The [Phase 5](phase-5-detection.md) version disagreement shows why.
- **Generalization.** Hold out entire locations and later periods. Report familiar-site and new-site results side by side.
- **Rare failures.** When zero misses occur, report the exposure count and the one-sided upper bound from [zero-failure.csv](assets/phase-14/zero-failure.csv). A short trial cannot defend a small miss rate.

Worked example. To defend a ≤2% priority-species miss rate with zero observed misses at 95% confidence needs about 149 independent priority encounters; a ≤1% claim needs about 299. If a pilot can gather only 100 such encounters, the honest bound is about 3%, and the correct statement is "consistent with up to about 3% misses", not "no misses".

## 6. Data and reporting

- Keep a versioned test report per release: commit, artifact digest, model and label versions, locked-set hash, taxonomy version, metric definitions, thresholds, intervals, sample sizes, missed cases and stop-conditions hit.
- Report each result in the [model-card](https://dl.acm.org/doi/10.1145/3287560.3287596) shape: intended use, factors (taxon, capture mode, site class), metrics with thresholds, evaluation data provenance and caveats. Accompany evaluation sets with a [datasheet](https://ai.stanford.edu/~tgebru/papers/datasheets.pdf).
- Separate, in the report and in any claim, CI results from camera compatibility, offline throughput, inference latency and alert delivery, as the [remote-build rule](../../AGENTS.md) requires.
- Keep identifiable footage, precise sensitive coordinates and recipient identities out of public artifacts and logs. Store the release report where the accountable institution can audit it.

## 7. Stop and rollback conditions

Halt promotion and revert the affected capability to manual review if any of the following occurs:

- any archive or historical import produces a dispatch action;
- any message reaches an unauthorized recipient;
- the priority-species miss-rate lower confidence bound exceeds the agreed limit;
- a data round-trip loses an observation, count or review revision;
- a taxonomy, checkpoint or threshold change moves a published result without re-evaluation;
- retention deletion is defeated by a backup restore.

A stop is a finding to report, not a failure to hide. Record the condition, the affected releases, the corrective action and the re-test that cleared it. Silence, timeout or a green pipeline is not evidence that a real area is safe.

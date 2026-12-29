# Phase 14 · Testing, evaluation and validation for BioTrack

[Validation protocol](phase-14-protocol.md) · [Evidence, sources and reproduction](phase-14-methods.md) · [Module acceptance matrix](assets/phase-14/validation-matrix.csv) · [Project scope](../../CORE.md)

**Decision — validate each capability against a named decision, in layers, before trusting any aggregate score.** Build four test layers (component, integration, offline model evaluation, field acceptance) and a fifth that never stops (production monitoring). Agree the acceptance rule with the Kerala Forest Department and the survey lead *before* an evaluation set is opened. Never promote a detector, a species label or a live-dispatch route on a single pooled accuracy number. Report every model result disaggregated by taxon, capture mode (day, infrared, monsoon) and site, and report every alert result as a decision margin, not a delivery acknowledgement. No BioTrack component, dataset or alert has been tested here; this is a desk study of how they should be.

This study completes a gap in the [research plan](README.md). The eight ordered questions each end in a decision, but none says how to decide that *the system built to answer them actually works*. Phases 1–13 establish requirements and propose trials; Phase 14 defines what evidence would accept or reject the implementation. It draws on the software-testing, AI-assurance and ecological-methods literature below and on the specific decisions already made in [Phase 5](phase-5-detection.md), [Phase 6](phase-6-identification.md), [Phase 7](phase-7-ecology.md), [Phase 9](phase-9-alerts.md) and [Phase 11](phase-11-architecture.md).

## 1. Two words the dossier keeps confusing: verification and validation

The AI assurance literature separates them, and BioTrack needs both. **Verification** confirms that a thing was built to its specification. **Validation** confirms, "through the provision of objective evidence, that the requirements for a specific intended use or application have been fulfilled" — the [NIST AI Risk Management Framework](https://nvlpubs.nist.gov/nistpubs/AI/NIST.AI.100-1.pdf) quotes ISO 9000 for this. Verification asks *did we build the feature correctly*; validation asks *does the feature help the person decide correctly*.

For BioTrack the distinction is load-bearing. A detector can pass every unit and integration test (verified) and still hide the one lion-tailed macaque that mattered (not validated). An SMS can return provider success (verified) and still arrive after the elephant has crossed (not validated). The NIST framework makes "valid and reliable" the *base* trustworthiness characteristic and warns that accuracy must be "paired with clearly defined and realistic test sets … representative of conditions of expected use", disaggregated "for different data segments". A single Kerala-pooled number violates that guidance by construction.

[ISO/IEC 25010:2023](https://www.iso.org/standard/25010) supplies the quality vocabulary the acceptance criteria should borrow: nine product characteristics, including *functional suitability*, *performance efficiency*, *reliability*, *interaction capability* (formerly usability), *security*, *maintainability* and — new in the 2023 edition — *safety*. BioTrack's [privacy and incident study](phase-13-privacy.md) already treats several of these as blocking gates; Phase 14 makes them testable.

## 2. A test pyramid sized to BioTrack's two uses

[ISO/IEC/IEEE 29119](https://committee.iso.org/sites/jtc1sc7/home/projects/flagship-standards/isoiecieee-29119-series.html) defines testing at organisational, management and dynamic levels and separates test *processes* (Part 2) from test *documentation* (Part 3). BioTrack does not need the full standard, but it needs its levels and its discipline of documenting what was run.

| Layer | What it proves | BioTrack scope | Cheapest failure it catches |
| --- | --- | --- | --- |
| **L1 · Component** | a unit behaves to spec | effort arithmetic, dedup keys, expiry check, schema validation, risk-rule evaluation, EXIF correction | an off-by-one that changes active trap-nights |
| **L2 · Integration / contract** | modules agree | import → observation → export; device journal → intake; incident → dispatch outbox; Camtrap DP round-trip | a corrected observation losing its media reference |
| **L3 · Offline model evaluation** | a model meets a task on held-out *sites* | detection recall/disagreement, per-taxon classification, burst counts, tracking | a classifier promoted on training-overlap sites |
| **L4 · Field acceptance** | the system helps a real decision | shadow survey card-to-report; supervised alert handoff with test recipients | a warning that arrives after the deadline |
| **L5 · Production monitoring** | it keeps working | drift, label loss, queue age, missed-heartbeat, false-alert workload | a silent camera that is treated as an empty forest |

The layering mirrors [Breck et al.'s ML Test Score](https://research.google/pubs/the-ml-test-score-a-rubric-for-ml-production-readiness-and-technical-debt-reduction/), which proposes 28 concrete tests across data, model, infrastructure and monitoring and treats *training data as something that itself needs testing*. That framing matches BioTrack's own finding in [Phase 5](phase-5-detection.md) that two MegaDetector versions disagree on 7,903 sequences at one threshold: the model is not the only moving part, so the evaluation must test the data and the wiring too.

**L1–L2 run in continuous integration. L3 runs on locked, versioned evaluation sets. L4 runs once per pilot with people. L5 runs forever.** A component may not skip a lower layer to reach a higher one. This is the concrete meaning of the [remote-build rule](../../AGENTS.md): CI produces the artifact and the test report, and the field device downloads exactly that artifact for L4.

## 3. What to measure for each module

The [acceptance matrix](assets/phase-14/validation-matrix.csv) maps the fourteen [first-release modules](../../CORE.md) to a test layer, a primary metric with its denominator, and an evidence source. The rules below are *proposed* and provisional until agreed locally; the point is the shape of each measure, not a fixed number.

- **Detection** — report recall and precision *per capture mode* against expert labels, not a pooled score, and keep the frames behind each recall figure. [Phase 5](phase-5-detection.md) already showed a threshold change moving thousands of sequences; the acceptance test must therefore state the threshold and the target recall together. The single most important acceptance question is the end-to-end *priority-species miss rate* (a rare animal that never reaches a reviewer), because that is the error a survey can least afford.
- **Species** — report recall, precision and the *unknown column* per taxon, with the six [known label gaps](phase-6-identification.md) (lion-tailed macaque, both hornbills, stripe-necked mongoose, Nilgiri marten, Nilgiri langur) accepted as manual-only until a locked-site test clears them. Promotion of any taxon requires a lower confidence bound, not a point estimate.
- **Counts and tracking** — score against per-burst maximum visible counts and an expert-adjudicated trajectory, and count merged or split tracks as errors. Do not let a track ID cross cameras.
- **Ecology** — the acceptance test is *sensitivity to method choice*: recompute RAI, richness and activity across encounter intervals, downtime assumptions and site sets, and require that any published comparison survives them. [Phase 7](phase-7-ecology.md) showed the same records yielding 21, 15 or 8 encounters under 15, 30 and 60 minutes; a report that hides this is a test failure.
- **Alerts** — measure *missed deadlines*, *false alerts per active camera-night*, duplicates, delivery delay and — decisively — the **decision margin** (deadline minus decision time) from [Phase 9](phase-9-alerts.md). A "delivered" status is not a pass.
- **Usability** — a 10-item [System Usability Scale](https://hci-studies.org/methods-and-measures/downloads/SUS_Brooke1996.pdf) score, task success rate and time-on-task, administered after realistic work. SUS is a benchmark, not a diagnosis, so pair it with observed task failures.
- **Data integrity and export** — round-trip a corrected burst through a pinned [Camtrap DP](https://camtrap-dp.tdwg.org/) schema and require that observation identity, count, review history and deployment link survive.

## 4. Disaggregated reporting, not a leaderboard

[Model cards](https://dl.acm.org/doi/10.1145/3287560.3287596) and [datasheets for datasets](https://ai.stanford.edu/~tgebru/papers/datasheets.pdf) are the reporting discipline BioTrack should adopt for every released model and every locked evaluation set. A model card forces the team to state intended use, the evaluation factors, the metrics *with their thresholds*, the evaluation data, and the caveats. A datasheet forces the evaluation set to declare how it was gathered, labelled, filtered and consented. Applied here, that stops three specific failures the earlier phases already flirted with:

1. **Borrowed benchmarks.** iWildCam macro-F1 and Caltech top-1 error ([Phase 6](phase-6-identification.md)) transfer to Kerala only as *upper bounds on hope*, because they use different locations and taxa. A model card makes the mismatch explicit; it cannot make it small.
2. **Site leakage.** Any evaluation must hold out whole camera locations, because the WILDS results collapse from 47.0 to 31.0 macro-F1 on unseen locations. Reporting "familiar sites" and "new sites" separately is mandatory, not optional.
3. **Single-number comfort.** An aggregate hides the class that fails. Mitchell et al. call for "intersectional" breakdowns; for BioTrack the intersections are *taxon × capture mode × site class*.

## 5. How many samples? Precision before pride

A recall figure without a denominator and an interval is not evidence. Two calculations fix the sample size before fieldwork, and both are reproduced in [sample-size.csv](assets/phase-14/sample-size.csv) and [sample-size.svg](assets/phase-14/sample-size.svg) by [sample_size.py](assets/phase-14/sample_size.py).

- **Estimating a proportion to a target precision.** For a desired 95% Wilson-interval half-width, the required number of independent trials rises sharply as the expected proportion nears 0.5 and as the width narrows. At a half-width of ±0.05 the requirement is 381 trials at p≈0.5 but only 82 at p≈0.95; at ±0.02 it is 2,398 at p≈0.5 and 465 at p≈0.95. The [Buderer](https://onlinelibrary.wiley.com/doi/10.1111/j.1553-2712.1996.tb03538.x) and [Bujang](https://pmc.ncbi.nlm.nih.gov/articles/PMC10137289/) treatments make the same point for sensitivity and specificity *with prevalence*: the sample needed for a sensitivity claim depends on how common positives are, which for a rare Western Ghats endemic can be brutal.
- **Bounding a rare failure.** When zero misses occur, the one-sided 95% upper bound on the miss rate is `1 − 0.05^(1/n)`. To defend a ≤2% priority-species miss rate with zero observed misses needs about 149 independent priority encounters; a ≤1% claim needs about 299. The "no failures, so we are fine" conclusion is only as strong as the exposure count behind it.

The practical consequence: a trial that shows 100 triggers and no missed tiger does *not* validate the detector. It bounds the miss rate only to roughly 3% at 95% confidence, and only for the sites and season actually sampled. [Shannon et al.](https://peerj.com/articles/532/) make the parallel point for occupancy: effort must be allocated between *sites* and *occasions* according to whether the target is rare and hard to detect, and rare low-detection species may need effort "logistically unrealistic" for a small pilot. BioTrack should say so out loud rather than pretend a short pilot settles it.

## 6. The traps this phase must name

- **Simulated alerts are not reduced conflict.** A notification drill shows software behaviour. [Phase 2](phase-2-conflict.md) already warns that snakebite, not elephant approach, dominates Kerala conflict deaths; no BioTrack test can claim prevented injury without a separate impact study.
- **RAI is a detection index, not a population.** [Palmer et al.](https://doi.org/10.1111/aje.12566) find RAI useful but condition-dependent; [Parsons et al.](https://academic.oup.com/jmammal/article/98/6/1547/4430381) show detection rate tracks density (r²≈0.80 in one system) far better than occupancy (r²≈0.27), and the "risky business" simulation shows RAI ratios bias toward the more detectable species. The ecology acceptance test must therefore report the encounter rule and effort, and must not let a validated pipeline imply a validated population estimate.
- **Green CI is not field readiness.** A passing pipeline proves code, not camera compatibility, monsoon uptime or operator acceptance. [Phase 11](phase-11-architecture.md) already requires these to be reported separately, and that separation is a testing rule, not a formatting nicety.
- **Test-set rot.** Taxonomy changes and model upgrades invalidate old labels; the [Phase 6](phase-6-identification.md) genus moves (*Urva*/*Herpestes*, *Nilgiritragus*/*Hemitragus*, *Bos gaurus*/*frontalis*) are exactly the kind of change that silently breaks an evaluation set. The locked set must carry a taxonomy version and be re-audited on every modelor label change.

## 7. Decision and what would overturn it

Adopt the five-layer scheme, the per-module matrix and the disaggregated-reporting rules above as BioTrack's validation standard. Gate live dispatch on L4 evidence that the *decision margin* is positive for the agreed exposures, gated on the survey track separately. Gate any survey claim on L3 evidence from held-out sites with intervals and disaggregated results.

This stands until field evidence shows the layers are the wrong shape — for example, if L4 reveals that the binding constraint is operator workload rather than model error, the acceptance rules should move from recall toward review throughput. That is a reason to keep L4 ahead of any large L3 investment, not to skip it.

The honest summary: **BioTrack can be verified cheaply and validated only expensively, in the field, with people, over a full monsoon.** Phase 14's job is to make sure that expensive validation is measuring the right thing.

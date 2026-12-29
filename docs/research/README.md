# BioTrack research plan

[Phase 14 · Testing, evaluation and validation](phase-14-testing.md) · [Validation protocol](phase-14-protocol.md) · [Evidence and reproduction](phase-14-methods.md) · [Acceptance matrix](assets/phase-14/validation-matrix.csv)

[Phase 13 · Privacy, security, ethics and law](phase-13-privacy.md) · [Legal review](phase-13-law.md) · [Incident procedure](phase-13-protocol.md) · [Approval register](assets/phase-13/approvals.csv)

[Phase 12 · UI/UX and dashboard design](phase-12-ux.md) · [Survey concept](assets/phase-12/survey.svg) · [Duty concept](assets/phase-12/duty.svg) · [Usability trial](phase-12-trial.md) · [Evidence](phase-12-methods.md)

[Phase 11 · System architecture and technology stack](phase-11-architecture.md) · [Contracts and trial](phase-11-protocol.md) · [Evidence and calculations](phase-11-methods.md)

[Phase 10 · Edge computing and hardware deployment](phase-10-edge.md) · [Field protocol and procurement](phase-10-protocol.md) · [Evidence and calculations](phase-10-methods.md)

[Phase 9 · Real-time alerts and connectivity](phase-9-alerts.md) · [Field protocol](phase-9-protocol.md) · [Evidence and replay](phase-9-methods.md)

[Phase 8 · GIS and spatial wildlife analytics](phase-8-gis.md) · [Kerala map](assets/phase-8/kerala.svg) · [Field protocol](phase-8-protocol.md) · [Evidence and reproduction](phase-8-methods.md)

[Phase 7 · Ecological analytics and biodiversity metrics](phase-7-ecology.md) · [Calculation rules](phase-7-protocol.md) · [Evidence and reproduction](phase-7-methods.md)

[Phase 6 · Species classification and identification](phase-6-identification.md) · [Evidence and methods](phase-6-methods.md) · [Kerala trial](phase-6-trial.md)

[Phase 5 · Wildlife detection and tracking](phase-5-detection.md) · [Evidence and methods](phase-5-methods.md) · [Field benchmark](phase-5-benchmark.md)

[Phase 4 · Existing solutions and competitors](phase-4-competitors.md) · [Evidence matrix](assets/phase-4/matrix.csv) · [Comparative trial](phase-4-trial.md)

[Phase 3 · Wildlife datasets and availability](phase-3-datasets.md) · [Coverage matrix](assets/phase-3/coverage.csv) · [Acquisition plan](phase-3-acquisition.md)

[Phase 2 · Human–wildlife conflict and early warning in Kerala](phase-2-conflict.md) · [Pilot protocol](phase-2-pilot.md) · [Evidence methods](phase-2-methods.md)

[Phase 1 · Camera trapping and wildlife conservation in Kerala](phase-1-kerala.md) · [Field companion](phase-1-field.md) · [Search log](phase-1-methods.md)

**Phase 0 · Scoping review and study design**

[CORE.md](../../CORE.md) defines the product idea. This plan asks which parts work under Kerala field conditions, what evidence would change the design, and what we can learn before choosing a technology stack.

**Start with one survey and one response scenario.** Follow an archived camera card from import to a verified survey report. Separately, trace a simulated elephant sighting from capture to acknowledgement. The first workflow can tolerate delays but must preserve rare sightings. In the second, a correct identification can still arrive too late to help.

Read the [initial evidence review](EVIDENCE.md) for findings and limitations, then use the [first study protocol](01-baseline.md) to collect evidence. No local performance figures have been established.

## What to research and in what order

Each row ends in a decision. The sequence reflects dependencies, not a delivery schedule. Work on field response requirements can begin alongside survey research.

| Order | Research question | Method and decision |
| --- | --- | --- |
| 1A · Field workflow | Where do survey teams lose time or records? | Observe a card import, time each task and check corrections. Pick the first task worth automating. |
| 1B · Response | What action can a warning enable, and how late is too late? | Walk through a past incident with responders using redacted details. Agree on freshness, verification, recipients and fallback before testing delivery. |
| 2 · Data access | Which Kerala species, seasons, camera settings and habitats can we evaluate? | Inventory permissions, labels, capture modes, deployment logs and gaps. Publish a coverage matrix without coordinates. Decide which claims can be tested locally. |
| 3 · Existing tools | What can teams already do with Wildlife Insights, AddaxAI or their current process? | Compare the same permitted task for offline use, review time, corrections, export fidelity, data terms and cost. Decide what to reuse or build. Check upload permission before using hosted tools. |
| 4 · Detection and review | Can triage save time without hiding wildlife? | Compare manual and assisted review on held-out sites. Audit predicted blanks, night footage and small animals. Decide whether to rank, defer or automatically filter records. |
| 5 · Species and counts | Which taxa can be named reliably? Can a herd be counted through occlusion? | Compare expert labels with per-species errors, unknowns and count errors per burst. Set review rules separately for each supported group. |
| 6 · Ecology and GIS | Which conclusions survive changes in effort and encounter rules? | Recompute detection rates, activity curves and maps across intervals and downtime assumptions. Check spatial sampling bias. Decide which comparisons to publish or suppress. |
| 7 · Alerts and connectivity | What happens during outages, clock drift and replay? | Use test recipients only. Measure missed incidents, false alerts per active camera-night, duplicates, delivery and acknowledgement delays. Determine whether a supervised field trial is justified. |
| 8 · Implementation | What equipment and software meet measured needs? | Compare offline throughput, power, bandwidth, storage, maintainability, licensing and cost per deployment against the preceding requirements. Record trade-offs before choosing a stack. |

## How to run each study

1. **Define the decision.** Name the person using the result, the current alternative, the outcome that matters and the error they can least afford. Write down what result would change the decision before testing.
2. **Review existing work.** Search this repository first. Then search scholarly indexes, Kerala Forest Department and Wildlife Institute of India publications, standards, original datasets and project documentation. Follow references and look for contradictory findings.
3. **Keep a search log.** Record date, source, exact query, filters, records screened, exclusions with reasons and links. Deduplicate by DOI or dataset version. Count repeated analyses of one dataset as related evidence.
4. **Screen for relevance.** Prioritize field studies with clear sampling, labels, effort and evaluation methods. Keep external benchmarks as comparison material. Exclude unsupported performance claims from estimates. Record missing details as unknown.
5. **Extract comparable evidence.** Record geography, habitat, season, taxa, day/infrared coverage, camera model, unit of analysis, sample size, reference labels, split method, metric denominator, uncertainty and rights. Keep image, burst, encounter and incident results separate.
6. **Decide and document.** State what the evidence supports, where it fails to transfer, the proposed decision and what could overturn it. Link the study here and its sources in the evidence log. Revisit a result when the deployment conditions or model change.

### Starter searches

| Question | Search string |
| --- | --- |
| Local sampling | ("Wayanad" OR "Periyar" OR "Western Ghats") "camera trap" ("effort" OR "trap nights") |
| Missed wildlife | "camera trap" ("empty" OR "blank") ("false negative" OR "recall") infrared |
| Generalization | "camera trap" species classification ("unseen locations" OR "site holdout") India |
| Survey interpretation | "camera trap" "relative abundance index" detectability "independent events" |
| Response | ("Kerala" OR "Western Ghats") elephant "early warning" ("response" OR "lead time") |

These are proposed searches. Record executed searches separately. The initial review was targeted and does not establish exhaustive coverage.

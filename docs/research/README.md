# BioTrack research plan

This is the entry point for BioTrack's research. It records what we set out to learn, in what order, and what each phase decided.

- **Where the evidence stands and what still needs research:** [STATUS.md](STATUS.md)
- **How these documents are written and named:** [STYLE.md](STYLE.md)
- **Initial evidence review and source limitations:** [EVIDENCE.md](EVIDENCE.md)
- **Product scope:** [CORE.md](../../CORE.md)

The owner-approved [access and deployment scope](../../CORE.md#users-access-and-deployment) now makes research/learning the primary experience, adds three access levels and requires Forest Department-controlled manual and automatic warnings. These are product requirements, not new evidence or validated capabilities; interpret earlier pilot protocols under this scope without weakening archive isolation or release safeguards.

Each phase has up to three documents: a **study** that states a decision, an **evidence** file with sources, methods and reproduction, and a **protocol or trial** that proposes the field test. Data, charts and scripts live under `assets/phase-N/`. The suffix on the third document varies with what that phase needs (protocol, trial, benchmark, pilot, acquisition); the table treats them as equivalent.

## Index of studies

| Phase | Topic | Study | Evidence | Protocol / trial / plan | Data |
| --- | --- | --- | --- | --- | --- |
| 0 | Scoping review and study design | [CORE.md](../../CORE.md) | [evidence review](EVIDENCE.md) | [first study protocol](01-baseline.md) | — |
| 1 | Camera trapping and conservation in Kerala | [study](phase-1-kerala.md) | [search log](phase-1-methods.md) · [field companion](phase-1-field.md) | [baseline protocol](01-baseline.md) | [assets](assets/phase-1/) |
| 2 | Human–wildlife conflict and early warning | [study](phase-2-conflict.md) | [methods](phase-2-methods.md) | [pilot protocol](phase-2-pilot.md) | [assets](assets/phase-2/) |
| 3 | Wildlife datasets and availability | [study](phase-3-datasets.md) | [methods](phase-3-methods.md) · [species audit](phase-3-species-audit.md) | [acquisition plan](phase-3-acquisition.md) | [assets](assets/phase-3/) |
| 4 | Existing solutions and competitors | [study](phase-4-competitors.md) · [Kerala initial inventory](phase-4-kerala-solutions.md) · [25-system deep dive](phase-4-kerala-deep-dive.md) | [methods](phase-4-methods.md) · [Kerala methods](phase-4-kerala-methods.md) | [comparative trial](phase-4-trial.md) | [assets](assets/phase-4/) |
| 5 | Wildlife detection and tracking | [study](phase-5-detection.md) | [methods](phase-5-methods.md) | [field benchmark](phase-5-benchmark.md) | [assets](assets/phase-5/) |
| 6 | Species classification and identification | [study](phase-6-identification.md) | [methods](phase-6-methods.md) | [Kerala trial](phase-6-trial.md) | [assets](assets/phase-6/) |
| 7 | Ecological analytics and biodiversity metrics | [study](phase-7-ecology.md) | [methods](phase-7-methods.md) | [calculation rules](phase-7-protocol.md) | [assets](assets/phase-7/) |
| 8 | GIS and spatial wildlife analytics | [study](phase-8-gis.md) | [methods](phase-8-methods.md) | [field protocol](phase-8-protocol.md) | [assets](assets/phase-8/) |
| 9 | Real-time alerts and connectivity | [study](phase-9-alerts.md) | [methods](phase-9-methods.md) | [field protocol](phase-9-protocol.md) | [assets](assets/phase-9/) |
| 10 | Edge computing and hardware deployment | [study](phase-10-edge.md) | [methods](phase-10-methods.md) | [field protocol](phase-10-protocol.md) | [assets](assets/phase-10/) |
| 11 | System architecture and technology stack | [study](phase-11-architecture.md) | [methods](phase-11-methods.md) | [contracts and trial](phase-11-protocol.md) | [assets](assets/phase-11/) |
| 12 | UI/UX and dashboard design | [study](phase-12-ux.md) | [methods](phase-12-methods.md) | [usability trial](phase-12-trial.md) | [assets](assets/phase-12/) |
| 13 | Privacy, security, ethics and law | [study](phase-13-privacy.md) | [legal review](phase-13-law.md) | [incident procedure](phase-13-protocol.md) | [assets](assets/phase-13/) |
| 14 | Testing, evaluation and validation | [study](phase-14-testing.md) | [methods](phase-14-methods.md) | [validation protocol](phase-14-protocol.md) | [assets](assets/phase-14/) |
| 15 | Software reuse and self-hosted integration | [study](phase-15-reuse.md) | [methods](phase-15-methods.md) | [integration plan](phase-15-integration.md) · [readiness gates](phase-15-readiness.md) | [assets](assets/phase-15/) |

## Phase 0 · Scoping review and study design

[CORE.md](../../CORE.md) defines the product idea. This plan asks which parts work under Kerala field conditions, what evidence would change the design, and what we can learn before choosing a technology stack.

**Start with one survey and one response scenario.** Follow an archived camera card from import to a verified survey report. Separately, trace a simulated elephant sighting from capture to acknowledgement. The first workflow can tolerate delays but must preserve rare sightings. In the second, a correct identification can still arrive too late to help.

Read the [initial evidence review](EVIDENCE.md) for findings and limitations, then use the [first study protocol](01-baseline.md) to collect evidence. No local performance figures have been established. [STATUS.md](STATUS.md) tracks which of these questions now have desk evidence, which have reproducible calculations, and which still require field work.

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

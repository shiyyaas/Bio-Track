# Study 01 · What does one camera card cost to review?

[Phase 1 study](phase-1-kerala.md) · [Evidence review](EVIDENCE.md) · [Research plan](README.md)

**Proposed pilot.** Decide whether BioTrack should first address blank review, species identification or metadata repair. Start with manual work so later comparisons have a baseline.

## Field walkthrough

Ask a survey reviewer to demonstrate a recent card import using authorized, redacted material. Ask what counts as a blank, how bursts are grouped, how they handle uncertain species, how they recover missing timestamps and which corrections delay the final report. Time each step separately. Record interruptions and distinguish active work from unattended processing.

In a separate walkthrough, ask a responder which decision an elephant sighting could change, when a message becomes stale, who verifies it and how outages are handled. Trace one simulated incident with capture, receipt, review and acknowledgement times. Replay an archived upload and confirm the expected outcome is zero live alerts. Do not contact operational recipients.

## Sampling and labeling

1. Inventory permitted material by deployment, active dates, downtime, habitat, season and day/infrared mode. Keep precise locations, identities and footage out of public notes. If local access is pending, rehearse on licensed sample data and label the results as external.
2. Select consecutive complete capture periods before looking at labels. Include blanks. Report missing files and exclude corrupt files from the readable denominator. Keep a separate challenge set for rare species, heavy rain, partial animals and herds. Never use this enriched set to estimate prevalence.
3. Keep original trigger groups intact. Mark each readable trigger as blank, nonblank or uncertain. A single visible animal, person or vehicle makes the trigger nonblank. Record all applicable categories, species if known and visible counts. Preserve uncertain cases for review.
4. Have a second reviewer independently label a random subset and difficult cases. Record disagreement on the random subset separately. Resolve disputes with a specialist or retain uncertainty.
5. For a later assisted trial, reserve entire sites for testing and keep nearby bursts together. Counterbalance reviewers across comparable batches to reduce memory effects. If only one site is available, report a feasibility pilot and defer claims about new sites.

## Record and calculate

| Measure | Definition |
| --- | --- |
| Blank share | Confirmed blank triggers / all readable triggers. Also report uncertain triggers as a separate share. |
| Manual burden | Active minutes per 1,000 readable triggers, broken down by task, plus total elapsed time |
| Metadata gaps | Deployments missing reliable timing, location or effort records / deployments inspected, separately for each field |
| Later assisted review | Compare minutes saved and reviewer corrections. Count confirmed wildlife triggers hidden as blanks / all confirmed wildlife triggers. Also count whole encounters lost. |

Report raw numerators and denominators by site and lighting condition. Show variation across deployments. For a larger trial, estimate uncertainty by resampling independent sites and size the study around the tolerated miss rate. A small pilot with zero misses cannot establish safety.

**Decision rule.** Rank tasks by observed reviewer time and consequences of mistakes. If blanks dominate, trial a reversible review queue. If identification dominates, test species suggestions. If missing deployment records prevent valid analysis, fix capture and import first. Agree acceptable error limits with researchers and responders before testing automation. Keep automatic deletion and live dispatch disabled during the pilot.

**Deliverables.** A redacted workflow diagram, coverage table, timing breakdown, disagreement log and one recommendation with its remaining uncertainty.

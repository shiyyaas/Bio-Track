# Phase 3 · Acquisition and field validation plan

[Dataset findings](phase-3-datasets.md) · [Evidence limits](phase-3-methods.md)

## Ask for a summary before moving footage

The first candidate is a cooperating Wayanad survey team because both prior phases identified regional evidence there. Alternatives include the Silent Valley, Eravikulam, Nelliampathy and Parambikulam study teams linked in [Phase 1](phase-1-kerala.md). Ask the relevant department and data custodian who can authorize use. Research publication does not establish availability. No partner has committed data.

| Priority | What to request | Decision it supports |
| --- | --- | --- |
| 1 | Aggregate inventory by season, habitat, device, trigger mode, active hours, independent station count, consecutive periods, blank labels, unknowns and missing files | Can we sample ordinary workload and reserve unseen sites? |
| 2 | Restricted, consecutive day and infrared trigger groups from more than one location and period, with setup images flagged, failures retained and people protected | How many real wildlife triggers would blank filtering hide? |
| 3 | Reviewed mixed-species bursts, small mammals, solitary and group elephants, difficult negatives and independently observed missed crossings | Can we identify rare animals and distinguish sensor failures from model errors? |
| 4 | Authorized continuous clips with frame timing, boxes, within-clip tracks, occlusion and visible counts | Can we count a herd through interruptions? Still-image classifications cannot demonstrate this. |
| 5 | De-identified alert, receipt and response times linked under local control to eligible exposures | Would the warning have changed a decision? Keep this separate from media model training. |

Request permission separately for viewing, local processing, cloud transfer, training, evaluation, publication of examples, redistribution and model release. Record attribution, expiration, retention, revocation, access limits and who handles incidentally captured people. If transfer is prohibited, ask whether custodian-run evaluation and aggregate reporting are allowed. If unclear, retain only the catalogue citation. Do not solicit personal or exact station details for the public repository.

## Minimum restricted inventory

- **Deployment** — opaque study, station and deployment IDs, sampling purpose, habitat, placement, season, device and firmware, mode, burst and delay settings, start/end and downtime uncertainty. Store precise geography separately under custodian control.
- **Trigger and media** — source and version, stable file and burst IDs, duplicate family, capture time and correction quality, day/IR/thermal/unknown, actual rain or obstruction when documented, readability, rights evidence and exclusions. A wet-season date does not prove rain. Darkness does not prove infrared capture.
- **Observation** — frame versus sequence label, original and accepted name, taxon authority version, blank/person/vehicle/domestic/wildlife/unknown flags, visible count, optional boxes and track IDs, reviewer disagreement, adjudication and origin of any automated label. Never infer an empty frame from missing annotations.
- **Effort and incidents** — keep the survey's independent encounter definition, paired cameras, active time and incident clock separate. See the [field guide](phase-1-field.md) and [warning protocol](phase-2-pilot.md).

## Keep tests independent

1. Restrict and de-identify source material before analysis. Assign a stable source version and validate file availability, file rights and media-to-label joins. Remove identifying content from derived examples, filenames, EXIF and thumbnails. Keep raw media and fine-grained manifests outside public CI.
2. Connect duplicates within and across releases using source IDs, exact file matching, near-duplicate review and time-adjacent bursts. Group paired views, camera moves at the same site, crops and augmentations with the parent. Where model pretraining overlap is unknown, disclose it.
3. Assign whole sites and later periods to held-out evaluation before tuning. Report geography and time generalization separately. With a single station, restrict claims to feasibility. Keep a naturally sampled workload set separate from an enriched rare-species challenge set.
4. Have two reviewers independently inspect a random subset, uncertain taxa and suspected misses. Record disagreement before adjudication. Stratify by site, day/IR, season, actual rain, distance, group size and camera configuration. Report missing strata explicitly.
5. Compare manual and assisted review minutes per 1,000 readable triggers, wildlife triggers hidden / confirmed wildlife triggers, entire encounters lost, per-taxon recall and precision, unknown rejection and visible-count error. For alerts report end-to-end timely coverage against independent opportunities. Publish denominators, failures and uncertainty across independent sites.

**Illustrative sample planning.** If 299 independent positive encounters yield zero misses, the exact one-sided 95% upper bound under independent constant miss probability is 1 − 0.05^(1/299), about 1%. This is arithmetic for one prespecified population, not a threshold for BioTrack. Hundreds of frames from one herd cannot supply 299 independent trials. Estimate clustering from a pilot, plan by safety-relevant stratum and agree acceptable uncertainty with field partners.

## Release decision

Allow external engineering comparisons with their geography plainly labelled. Report Kerala performance only for strata with permission, an independent reference set and adequate precision. If clean local data remain scarce, keep human review enabled, publish missing coverage and limit the demonstration to offline processing. No evidence here authorizes live notifications.

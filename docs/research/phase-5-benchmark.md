# Phase 5 · Proposed Kerala field benchmark

[Detection study](phase-5-detection.md) · [Sources by ID](assets/phase-5/sources.csv) · [Acquisition rules](phase-3-acquisition.md) · [Comparative trial](phase-4-trial.md) · [Warning pilot](phase-2-pilot.md)

**Status** — Proposed research design. No local footage, deployed hardware or response team was tested. The first decision is whether to reorder survey review safely. Count automation and warnings require separate evidence.

## 1. Build two complementary samples

Obtain approved, consecutive deployments with complete triggers, blanks, corrupt files, outages and camera settings. Use this sample to measure operational burden. Separately assemble an enriched challenge set for rare species, severe rain, blocked lenses, insects, moving foliage, distant birds, partial animals and overlapping herds. Report it separately because enrichment changes precision and workload.

- Seek contrasting forest interior and fringe deployments across Wayanad, Periyar and other participating landscapes. Include Asian elephants with calves, gaur, wild boar, deer, cats, macaques, small mammals and birds where present. Mark missing strata explicitly. Record day colour, twilight, IR, wet/dry conditions, camera model, trigger delay, burst spacing, video frame timestamps and resolution.
- Group paired cameras, near duplicates and related passages before splitting. Assign entire sites to training, calibration and locked test sets. Reserve a later season to check drift. If sites are scarce, rotate held-out sites for exploration and collect fresh deployments before confirmation. Exclude any data used for tuning from final estimates.
- Keep source media and location keys restricted. Publish only safe aggregate strata. Route human captures to approved reviewers. A person detection alone cannot determine authorization. Preserve source timestamps, timezone corrections and camera downtime privately. Quarantine unreadable inputs and surface them as failures.
- Have two reviewers independently inspect full triggers without predictions, including jointly negative cases. Adjudicate disagreements. Annotate visible boxes, broad class, species certainty, partial visibility, visible count and first visible time. For video, label frame-level identities only across defensible joins. Keep ambiguous re-entry as unresolved and report how often it occurs. Use a separate observer or paired view for missed physical passages where authorized. Camera images alone cannot reveal failures to trigger.

## 2. Run paired comparisons

| Stage | Hold fixed | Change one factor at a time | Primary decision |
| --- | --- | --- | --- |
| Triage | Unmodified triggers, class mapping and review policy | v5a, Redwood, Cedar at native resolution, then matched resolution | Lowest reviewer minutes at the required trigger recall |
| Difficult targets | Same detector and calibration sites | Raw, tiled, enhanced, then locally fine-tuned inputs | Added verified recoveries versus false boxes, delay and energy |
| Photo burst | Same retained boxes | Peak count, simple matching, learned association if justified | Error on visible peak and separately on resolvable distinct animals |
| Video | Same timestamped boxes and retention floor | SORT, ByteTrack, BoT-SORT, OC-SORT, then selected tracker settings | Count bias, identity continuity and first detection delay |
| End to end | Locked sites and capture order | Chosen pipeline against manual and Phase 4 comparator | Review time, residual misses, failures and warning delay |

Replay video at native cadence and at 5 and 1 updates/s where supported. Include skipped frames and clock discontinuities. Compare tracker performance on expert boxes and detector boxes to isolate association errors. Tune buffer duration on validation clips. Test two animals crossing, one leaving and returning, a calf hidden behind an adult and a camera shaking in wind. Reset between independent clips. For every count, retain the supporting timestamp or trajectory and the review decision.

## 3. Define success before opening the test set

1. Agree with field partners on minimum recall by use case, tolerable review minutes per shift, maximum delay, acceptable false notifications and count bias. Freeze thresholds, versions and exclusions. Source Q82 reports animal precision 82% and recall 92% at 90% confidence in a Canadian study. A score threshold does not specify recall in Kerala.
2. Plot precision–recall curves by broad class and capture mode. Precision = TP / (TP + FP). Recall = TP / (TP + FN). Count each trigger once for presence. For boxes, match class-consistent pairs one to one at IoU ≥ 0.50 and also report AP averaged over 0.50 to 0.95 in 0.05 steps. Report small-object misses by original pixel area. Include positive failed inputs in operational misses when truth is known. List unknown failures separately.
3. Compare priority queue size, false positives per 1,000 verified blank triggers and timed reviewer minutes per 1,000 incoming triggers at matched validation recall. Randomize review order and balance reviewers across methods. Audit both disagreements and a random sample of agreements, including negatives. Weight by inverse inclusion probability if verification is sampled. Never infer a blank from silence.
4. For tracking, report HOTA with detection and association components, IDF1, identity switches and fragments per annotated clip. For each count target, average absolute error and signed prediction minus truth across clips. Show overcounts and undercounts separately for solitary and grouped animals. Exclude unresolved unique counts only from that endpoint and disclose the denominator. Keep independent encounter rules separate. Any later survey rate must state the encounter interval, active camera-trap nights and downtime exclusions.
5. Resample entire sites with paired outputs for 95% intervals and show site-specific results when clusters are few. As a planning illustration, with zero misses among n independent positive triggers, the one-sided 95% exact recall lower bound is 0.05 raised to 1/n. Reaching 0.95 needs 59 successes and reaching 0.99 needs 299. Repeated frames from a herd cannot supply these independent trials. Plan around site clustering and each critical stratum. Insufficient coverage leaves a decision open.

## 4. Budget processing and warning time separately

MD reports informal mixed user and maintainer estimates for MDv5/Redwood on roughly 13,000 Snapshot Karoo and Idaho Camera Traps images. For planning, hours = 100,000 / (images per second × 3,600), assuming sustained rates without additional transfer or review.

| Example hardware | Reported images/s | Calculated hours per 100,000 |
| --- | ---: | ---: |
| i7-12700 single core | 0.5 | 55.56 |
| Desktop RTX 3050 | 4.2 | 6.61 |
| RTX 4090 | 17.6 | 1.58 |

Q60 reports 0.276 seconds/image on Jetson Nano with TensorRT and 2.83 on Raspberry Pi in a 1,000-image classification stress test, with minority-class concerns after optimization. Those timings cannot size a Pi 5 or Orin Nano detector. Q70 offers an infrared RT-DETR candidate for later study.

Compare a workstation, Pi 5 and Orin Nano with the same local replay. Log power mode, accelerator, runtime, weight hash, input size, batch and camera decode cost. Test supported FP32, FP16 and INT8 paths using calibration data disjoint from the test set. Recheck per-stratum misses after conversion. Measure cold start, warm median and p95 delay, sustained throughput, peak memory, joules per trigger, thermal throttling, storage growth and backlog recovery after a link outage.

Timestamp capture, first visible animal, device receipt, first usable box, restricted review, transmission, test receipt and acknowledgement. Report undelivered and stale cases separately from latency percentiles. Test duplicate uploads, delayed SD-card imports, offline queues and restarts with test recipients only. Batch retrieval cannot provide an immediate warning.

## 5. Promotion and rollback

Advance only when each agreed safety floor is supported by its lower confidence bound and costs remain within agreed limits. Keep underrepresented strata in manual review. If tracking improves identity scores but inflates herd counts, retain the peak and review disputed passages. If an upgrade shifts misses by site or lighting, revert to the last validated configuration and re-audit shared negatives. Preserve all triggers under the approved retention policy. This trial authorizes neither automatic deletion nor live dispatch.

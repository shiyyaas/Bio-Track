# Field companion · From a memory card to a defensible result

[Kerala study](phase-1-kerala.md) · [Search log](phase-1-methods.md) · [Baseline protocol](01-baseline.md)

Proposed workflow for the [Kerala study](phase-1-kerala.md). Confirm local permission, safety, community consultation and data handling procedures before field use. This is a design proposal, not a departmental operating procedure.

## Before and during sampling

1. **Choose a question.** For forest-wide monitoring define the sampling frame, habitats, season, site selection and survey duration. For targeted detection document why a trail or boundary was chosen. For paired identification specify whether one or both views are required. Freeze rules before counting.
2. **Register station and deployment separately.** A station is a sampling location. A deployment records one device at that location for an interval. Moving a camera starts a new deployment. Keep restricted coordinates and coordinate accuracy separately from a shareable site code.
3. **Set up and check.** Record height, bearing, slope, habitat, trail or attractant, camera model, trigger mode, flash, sensitivity, burst length, delay, storage, battery and reference clock. Use authorized walk tests to check framing at different distances and confirm timestamps. Flag test images.
4. **Service by observed risk.** Check lens obstruction, condensation, vegetation, water ingress, batteries, storage and clock drift. Log the last known good and first known bad observation when failure time is uncertain. A quiet card alone cannot prove downtime. In Ranthambhore (f0) random units were visited every 5–7 days. Treat that as a field example only. Test Kerala service intervals against access, disturbance and actual failure logs.
5. **Recover and verify.** Log retrieval time, card ID, deployment ID, file count and checksum. Verify a protected copy before card reuse. Preserve originals, duplicate references, corrupt files and ambiguous timestamps. Keep device time, corrected local time with offset and correction evidence. If the clock reset cannot be resolved, exclude affected records from hourly summaries.

## Processing and review

| Stage | Record | Failure to guard against |
| --- | --- | --- |
| File | Unique file ID, deployment, capture time, checksum | Repeated import counted twice |
| Trigger | Files from a single activation, original sequence ID when available | Treating burst length as animal abundance |
| Observation | Species or unknown, visible count, reviewer and revision | Forcing one label onto a mixed group |
| Encounter | Station, species, member triggers, rule version, matching rationale | Double-counting paired views or merging distinct groups |
| Incident | Freshness, zone, decision, delivery, acknowledgement and resolution | A historical import causing a live warning |

Keep the review states blank, wildlife, person, domestic animal, vehicle, setup, unreadable and uncertain distinguishable. Allow multiple labels. Route disagreements and unusual sightings to a second reviewer. Preserve original model scores when correcting labels. Validate a sample of easy cases as well as difficult ones.

## Worked example · Synthetic paired station

Two cameras face a single crossing for ten complete nights. A fails on nights 4–5 and B on nights 5–6. For a simple presence survey a station is active if either camera is working. An identification study requiring both views uses a different denominator.

| Measure | Calculation | Result |
| --- | --- | --- |
| Device-nights | 8 + 8 | 16 |
| Station-nights with at least one view | 10 minus night 5 | 9 |
| Station-nights with both views | 10 minus nights 4, 5 and 6 | 7 |

Suppose both cameras record the same species at 19:00, 19:20 and 19:55 on night 2. Collapse paired views, then group consecutive station records with gaps under 30 minutes. A gap of exactly 30 minutes starts a new encounter under this example rule. Six camera records become three station observations and two encounters. The single-view-eligible detection index is 100 × 2 / 9 = **22.22 encounters per 100 active station-nights**. Both events qualify for the two-view analysis here, giving 100 × 2 / 7 = **28.57**. Never reuse the numerator without checking eligibility.

For partial nights report operational hours and the conversion rule. Mark unknown intervals separately and recompute plausible bounds. With zero eligible effort return unavailable. See [the earlier counting example](EVIDENCE.md#why-the-counting-rule-matters) for the effect of changing the gap reference.

## Before publishing a report

- **Distribution** — Show confirmed detections, active sites with no detections, unknown effort and unsampled sites distinctly. Compare maps at common effort and sampling design. Coarsen or withhold rare locations.
- **Occupancy** — Build repeated station-by-occasion histories with detected, surveyed without detection and unavailable states. Check whether site use remains stable during the sampling period and whether there is enough replication to estimate detectability. For wide-ranging animals interpret short visits cautiously.
- **Activity** — Use corrected local time, eligible encounters and operational hours by time bin. Show sample counts and gaps. Compare day/night mode and season. Do not smooth sparse records into precise peaks.
- **Diversity** — Compare accumulation at matched effort with station-level uncertainty. Label any diversity calculation based on detection frequencies accordingly. Camera placement and visibility affect those frequencies.
- **Privacy** — [Sharma and colleagues, e0](https://doi.org/10.1002/2688-8319.12033) discuss incidental human imagery. Agree access, review, retention and reporting responsibilities locally. Keep identifiable media out of shared exports, strip embedded coordinates and check filenames and thumbnails. Route concerns to authorized reviewers. A person in a frame does not establish wrongdoing.
- **Response** — A camera's location is a last observation. Test delayed uploads, missing location, duplicate messages and failed delivery with test recipients. Record capture-to-receipt and receipt-to-acknowledgement separately. Follow the [baseline protocol](01-baseline.md) before proposing operational use.

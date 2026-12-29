# Phase 4 · Comparative trial design

[Study](phase-4-competitors.md) · [Evidence](phase-4-methods.md) · [Sources](assets/phase-4/sources.csv)

This is a proposed experiment, linked to the [desk review](phase-4-competitors.md). No product has been run on BioTrack footage. Use the [empty result sheet](assets/phase-4/results.csv) to record one row per case, configuration, operator and repeat. Keep confidential evidence outside Git.

## Kerala-specific comparators (proposed)

Use the [initial Kerala inventory](phase-4-kerala-solutions.md) to request approved demonstrations and integration specifications for GEC Idukki monitoring, Pulpally and other warning programmes, BIOMIS, the Forest Department research application platform, the Forest Geo-Portal and the secure conflict GIS-MIS. Evaluate software and programmes as separate categories. Test a cleared camera-event handoff, a permitted GIS/data round-trip, a synthetic application-to-dataset authorization flow, and disclosure-safe public summaries. Do not file real applications, obtain restricted records or send live alerts for testing. Record unsupported or inaccessible capabilities as unverified, not absent.

The [restored detailed study](phase-4-kerala-deep-dive.md) expands the local candidate list. Its integrations are optional only; Phase 15 requires a self-contained warning and research workflow, using synthetic evidence for any partner handoff test. Test researcher-owned archive import and correction, redacted project incident context and limited public registration without any mandatory government service.

## Comparators

- **Survey** — Existing manual process, Timelapse, AddaxAI Desktop and the same AddaxAI output reviewed through Timelapse. Add TRAPPER or Agouti if the actual bottleneck is shared curation. Compare a hosted tool only with approved data terms.
- **Response** — Existing reporting reconstructed from a redacted incident, Connect with a test inbox, Connect through Gundi into a test EarthRanger project, and Nightjar if demonstration equipment is available. If equipment is unavailable record untested. Compare hardware-dependent systems separately from replay.
- **Evaluation** — Use matched batches of comparable difficulty. Alternate order across reviewers so familiarity does not reward the second interface. Freeze model weights, thresholds and test data. Report operator experience, training time, hardware and network conditions. Keep entire bursts, stations and derivative datasets together across splits as specified in [Phase 3](phase-3-acquisition.md).

## Survey acceptance cases

| ID | Input and task | Evidence to collect |
| --- | --- | --- |
| A1 | Disconnect the network after provisioning. Import a complete authorized card with stills, IR, blanks, videos, one corrupt file and one duplicate. Repeat the import. | Reconcile all files, reasons for skips, duplicate IDs, processing time, disk use and features that stopped working. |
| A2 | Review a mixed herd, similar civets, a partial animal, a person and night blanks. Reprocess after a correction. | Human minutes per 1,000 readable triggers, whole encounters lost, class errors, uncertain cases and whether human edits survive. Independently inspect predicted blanks. |
| A3 | Use isolated frames at 09:00, 09:30, 10:00 with counts 1, 3, 2. Repeat with a gap one second longer. | Record interval boundary, grouping, peak count, and results when a timestamp is unknown. Compare against the intended rule rather than one universal answer. |
| A4 | Two devices cover ten nights. A is down on 4–5, B on 5–6. Compare device, any-view and both-view effort. | The [worked example](phase-1-field.md) gives 16 device-nights, nine any-view and seven both-view station-nights. Identify assumptions required to reproduce each. |
| A5 | Export and re-import a corrected, multi-species encounter with missing GPS and a clock correction. | Compare original and imported deployments, media links, taxa, counts, review state, time offsets and lost fields. Verify the selected Camtrap DP schema version and retain a restricted audit supplement where needed. |
| A6 | Export a synthetic privacy case with visible people, EXIF, sensitive filenames, thumbnails and message previews. | Inspect every derivative and recipient. Stop release if identities or restricted locations leak. Record what happens to stored originals. |

## Response acceptance cases

Use the [16 existing scenarios](assets/phase-2/replay.csv) and [timing definitions](phase-2-pilot.md). Disable operational and public delivery. Use fictional zones, isolated test accounts and a recipient allowlist.

| ID | Difference to isolate | Required observation |
| --- | --- | --- |
| B1 | Same old capture via SD upload, buffered live feed and unknown origin | All three stay out of live dispatch. Log capture age and clock uncertainty independently of upload route. |
| B2 | A first message queues but fails to reach anyone while the next detection falls inside cooldown | Compare queue, delivery, human acknowledgement and escalation records. Missing acknowledgement remains unresolved. |
| B3 | An elephant alert forwarded to a map is reclassified as livestock | Verify the corrected original, linked follow-up, audience and acknowledgement. Check for a misleading stale map marker. |
| B4 | Sensor has no GPS, a site assignment changes or two divisions share a boundary | Record skipped events, exception ownership and handoff. Never invent a location. |
| B5 | Test nominal coverage, poor connectivity and restoration after expiry | Record losses, duplicate notifications, median and tail delay, plus the share of eligible exposures receiving timely decisions. Include missed triggers and report unknown deadlines separately. |
| B6 | Test an approved Malayalam text and audio mock-up with local reviewers | Measure whether recipients identify location, uncertainty, observation age, authorized action and cancellation correctly. No public warning. |

## Decision rules

Use **pass, partial, fail or untested** with a reference to evidence. Compare human time and total cost only among options that meet safety and rights requirements. Set tolerable misses, review delay and false alerts with the field team before observing results. Avoid a weighted feature score that can conceal a critical failure.

- **Adopt** when the existing workflow meets the agreed outcomes, works under field constraints and permits export and exit.
- **Adapt** when a bounded change such as a translation, effort reconciliation or linked correction demonstrably closes a gap. Re-run the failed case on the adaptation.
- **Build** when a required outcome remains blocked across credible alternatives, or incremental integration cost exceeds a scoped replacement. Preserve the evidence and revisit after release changes.
- **Pause live use** when provenance, audience control, privacy or reliable handoff cannot be demonstrated. Offline research can continue.

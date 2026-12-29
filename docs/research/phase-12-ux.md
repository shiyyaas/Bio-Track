# Phase 12 · UI/UX and dashboard design for BioTrack

[Usability study](phase-12-trial.md) · [Evidence and design checks](phase-12-methods.md) · [Project scope](../../CORE.md)

**Decision** — Give survey teams a work queue and responders a persistent duty inbox. A survey filter can hide yesterday's observations. It must never hide today's open incident. Conversely, importing an SD card with a recent elephant image must never offer a dispatch action.

This is a proposed design for Kerala. The screens use fabricated records. No forest officer, reviewer or responder has tested them. The design leaves the technology choice open. The updated [product scope](../../CORE.md#users-access-and-deployment) requires three first-release experiences: an educational portal with limited public self-registration and anonymous published browsing, an approved researcher workspace for historical imports, review, corrections, redacted own-project incident context, graphs, maps, species and research exports, and a Forest Department admin workspace that includes the research tools plus camera operations, researcher approval and manual/automatic incident warnings. The original usability findings and proposed trials remain unvalidated.

## 1. Choose the starting screen by task

|Candidate|Strength|Failure to test|
|---|---|---|
|One wall of metrics|Familiar monthly briefing|Big totals hide failed files, missing effort and unaccepted incidents. Keep as a saved report.|
|Map first|Useful for investigating a location, route or coverage gap|Overlapping markers, slow tiles and uncertain positions obscure urgency. Always provide the equivalent list.|
|Work queues with linked detail|Each count opens the records that explain it. A dedicated inbox can survive a change of survey.|Switching between workspaces may hide context. Test a new incident arriving midway through a correction.|

Start with the third option. Provide direct links to the map or inbox for teams who start there. Remember the last survey separately from the current duty context. Label project, date range, capture timezone, freshness and training status on every relevant view. A saved link must recheck permission and current revision. Screen preference grants no authority.

![Synthetic desktop survey showing unresolved bursts, import status and a camera exception](assets/phase-12/survey.svg)

*Figure 1. Desktop concept. Of 100 bursts, 62 are verified, 24 await review, ten need a specialist and four have unreadable media. Separately, import 07 has 240 verified files, 52 waiting and eight failed checks. [Underlying counts](assets/phase-12/survey.csv). The duty shortcut is outside the survey filters.*

The first question is what needs attention. Select a bar to open that exact filtered list, retain the denominator and return to the same position. File verification means a successful integrity check. Burst verification means a human decision. Use those full labels in production. Never combine the two percentages. Below the exceptions show recent approved sightings with capture date, taxon, station alias and review state. Distinguish a newly imported old image from a new capture.

## 2. Navigation and information hierarchy

|Destination|Primary decision|Essential detail and next step|
|---|---|---|
|Survey overview|Can the survey be finalized?|Outstanding bursts, failed imports, incomplete effort and latest verified sightings. Open the blocking list.|
|Media and review|What animal evidence is supported?|Gallery filtered by date, verification, species, deployment and location. Open the full burst, edit and compare revisions.|
|Cameras|Is this station collecting usable evidence?|Last contact, last usable capture, battery and storage sample times, maintenance, clock and downtime. Open deployment history.|
|Explore|Where and when were animals detected?|Linked map, accessible results list, activity and effort comparisons. Replay historical layers with an explicit date.|
|Species|What does this label mean locally?|Malayalam, English and scientific names, sourced habitat, conservation assessment date and approved local records. Flag ambiguous names.|
|Reports|Can this result be shared?|Frozen survey or incident snapshot, exclusions, disclosure preview and export validation.|
|Settings|What changes if this rule is applied?|Show old and proposed values, affected surveys, recipients or zones, effective date and recovery path. Simulate separately from saving.|
|Duty inbox|Who must act before the opportunity expires?|Current incident revision, uncertainty, acceptance, escalation and correction history. Remains reachable outside survey navigation.|

On a wide display keep the queue and evidence visible together. On a narrow phone prioritize one task, the active record ID, status and a clear return path. Preserve unsaved work when opening duty details. Avoid automatic navigation to another animal while the user is typing. Hide large media behind an explicit load action on weak links. Keep the last successful update visible even when refresh fails.

## 3. Reviewing a camera burst

[Wildlife Insights](https://www.wildlifeinsights.org/get-started/identify-images/sequence-projects) documents sequence-level progress and the number of images affected by a confirmation. Its [tools guide](https://www.wildlifeinsights.org/get-started/identify-images/other-tools) includes shortcuts and bulk edits. [AddaxAI Desktop](https://addaxdatascience.com/addaxai/) supports local work. Benchmark these workflows before building a replacement, following [Phase 4](phase-4-trial.md).

1. **Import.** Show camera, deployment dates, inferred timezone, duplicates, unreadable files and missing coordinates before commit. Mark every card batch “Archive only · No alerts”. Offer resume and an itemized failure report. The [Connect guide](https://connect.addaxai.com/upload-sd-card/) describes resuming missing files and suppressing species alerts for card uploads.
2. **Inspect.** Keep a filmstrip with frame numbers, current selection and gaps. Allow original and enhanced IR views side by side, zoom, frame stepping and reversible box overlays. Mark any processing. A missing frame cannot be judged blank. For video expose playback speed, timestamps and burst-local track IDs.
3. **Decide.** Offer animal, person, vehicle, blank and unusable evidence, allowing co-occurrence where meaningful. Separate an unknown animal from a known species with an uncertain count. Support a conservative minimum count and specialist referral. Human presence alone cannot establish authorization. Restrict human imagery.
4. **Correct.** Pair each box with an independently selectable row for taxon, count and track. Provide numeric position and size controls alongside drag handles. Preview the exact frame range and exceptions before batch application. Exclude unreadable, conflicting and already reviewed items by default. A filter change clears the selection after warning.
5. **Commit.** Show “Saved on this device”, “Sync pending”, “Confirmed by server” or “Conflict needs review”. Keep the earlier assertion visible. Undo appends a correction. A conflict view compares base, local and current values. Return to the same record after a failed save.

**Test suggestion timing.** A model score should be labelled with its source, version and applicable calibration scope. Avoid implying that a score of 0.92 means a 92% chance of a correct Kerala identification. Compare visible suggestions against an initial independent choice followed by reveal on an audit subset. Include confident wrong predictions, blank frames hiding small birds, mixed herds, rain, twilight and IR. A specialist queue containing only low scores cannot expose confident errors. Keep this experiment out of urgent duty decisions. See [Phase 6](phase-6-trial.md) and the [human factors evidence](phase-12-methods.md).

## 4. Duty inbox and field handoff

![Training incident B14 online awaiting acceptance and offline with unknown outcome](assets/phase-12/duty.svg)

*Figure 2. Two states of the same synthetic phone incident. Left, the server reports no acceptance. Right, connectivity has failed and acceptance is unconfirmed. The two-minute interval comes from the [Phase 9 training message](assets/phase-9/messages.csv). It is not an approved operational deadline.*

Order actionable items by remaining decision time and agreed severity. Explicitly separate unknown time or location cases for urgent review. Show a stable incident ID and revision, possible species, evidence quality, group size if supported, approved zone alias, capture time, age, expiry and responsible party. Show the date across midnight. Keep the distinction between camera location and current animal location on both map and list.

|Event|What the operator sees|Interaction rule|
|---|---|---|
|New candidate|Possible elephant · review needed|Open evidence and policy. No automatic public warning.|
|Release accepted by provider|Delivery pending · no responder acceptance|Display provider evidence independently of duty ownership.|
|User reviews and accepts|Confirm B14 revision 2 and responsibility|Send once and wait for server confirmation. Display owner and time only after confirmation.|
|Connection lost after tap|Acceptance unknown · last sync time|Expose the approved offline fallback immediately. Reconcile before any retry.|
|New revision while reading|Updated evidence · previous decision superseded|Preserve reading position and show changes. Require a decision on the current revision.|
|Expired on reconnect|Expired · retained for history|Remove the acceptance action. Never reset expiry. Show any unresolved follow-up separately.|
|Resolved or withdrawn|Who closed or corrected it, when and why|Maintain an audit trail. Distinguish a withdrawal from a successful response.|

Use a single prominent interruption for a material change, with an inbox history that persists until handled. Repeated frames update one incident. Do not announce a countdown every second, steal focus on refresh or silently reorder the selected row. Offer a way to pause visual list motion while preserving a visible count of incoming work and accurate deadlines. An old training screenshot or copied message must remain identifiable as training. The server enforces [Phase 11 eligibility](phase-11-protocol.md) even when a client is stale.

## 5. Ecological charts and map design

|Question|Default view|Guard against|
|---|---|---|
|How much work remains?|Horizontal counts with direct labels and drill-through|Changing denominators, double-counted statuses and hidden failures|
|Which cameras need attention?|Exception list plus separate contact, exposure and processing timelines|Inferring zero wildlife or active effort from a heartbeat|
|Which sites differ?|Aligned dots or bars with counts, active nights, grouping interval and uncertainty|Ranking sites by raw images or presenting RAI as population|
|When are detections concentrated?|24 hourly bins in IST with sample counts, review coverage and known observation gaps|Treating unreviewed predictions as verified activity or missing hours as zero|
|Are more species appearing?|Accumulation by comparable effort with uncertainty, taxonomic scope and sample coverage|Comparing unequal collection periods without effort|
|Where are detections clustered?|Generalized points or cells, distinct effort layer and linked table|Presenting effort hotspots as corridors or disclosing rare species|

**Worked comparison.** Assume the same species, complete review and a 30-minute independent encounter interval. Station A has 12 encounters over 120 active trap-nights. Station B has four over 20. A has more encounters, yet its RAI is 10 versus B's 20 per 100 active trap-nights. One additional encounter at B changes its rate by five. Display the raw counts and effort alongside both rates. This synthetic example establishes no population difference. With unknown effort suppress the rate and explain what is missing. Follow [Phase 7](phase-7-protocol.md).

**Map interaction.** Separate historical playback and current duty layers. Selecting a cell highlights the matching rows and announces how many records changed. Make “Search this area” explicit. Resetting a map must not reset review decisions. Give users a list when tiles fail, zoom buttons, keyboard navigation and a non-drag boundary editor. For buffer changes show effective dates, overlaps, uncertain cases and a test-only impact preview. Review boundary ambiguity under [Phase 8](phase-8-protocol.md).

**Sharing.** Preview the actual generalized export, including its legend, suppression rules and units. Check the download, thumbnails, EXIF, page titles, copied links, tile payloads and cached results for hidden precision. A blurred marker with precise source data is unsafe. If a filtered count can identify a sensitive record, withhold the result. On shared devices prevent a new session from inheriting restricted previews.

## 6. Malayalam, accessibility and adverse conditions

Target WCAG 2.2 AA for the proposed web experience. Verify applicable Indian government requirements with the commissioning authority. The [evidence notes](phase-12-methods.md) distinguish standards, guidance and our proposed defaults.

- **Language.** Keep the language switch available mid-task without resetting a form. Mark page and passage languages, support Unicode Malayalam shaping and test line breaks, selection and search with real names. Preserve incident IDs and unambiguous times across languages. Have Malayalam-speaking field staff explain acceptance, uncertainty, expiry and closure in their own words. Do not ship unreviewed machine translations.
- **Input.** Use visible focus, logical tab order and native controls. Provide alternatives to drag, hover, swipe and colour. Scope shortcuts to the active editor, disable them in text entry and allow remapping or disabling. Restore focus after dialogs. Use generous touch targets and test sunlight, wet hands and gloves on actual field devices.
- **Charts and motion.** Include a plain-language takeaway and a table with the same filters. Test screen readers, keyboard-only use, 200% text size and narrow reflow. Provide a text route around complex maps. Respect reduced motion and avoid flashing. Announce completed work politely and reserve urgent announcements for meaningful changes.
- **Failures.** Distinguish “No matching records”, “No active effort”, “Data unavailable”, “Restricted”, “Still processing” and “Last known result”. Give each an appropriate next action. Show stale data with its timestamp. A cached empty inbox cannot establish that nobody needs help.
- **Connectivity.** Load text and small previews first. Show pending changes, local retention and estimated media size. Acknowledge metadata receipt separately from media upload. Provide offline access to the approved fallback procedure without embedding private contacts in public assets.

## Recommended first design trial

Compare the survey and duty concepts with the existing tools and a combined dashboard using the [18-task study](phase-12-trial.md). Prioritize correct incident ownership, protection of sensitive records and recovery of edits over faster clicks. Revisit navigation if users miss a duty item during survey work. Revisit the suggestion design if it increases confident mistakes. No live notification or production readiness decision follows from a static design review.

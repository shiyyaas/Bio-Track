# Phase 9 · Incident delivery and field evaluation

[Study](phase-9-alerts.md) · [Sources and simulation](phase-9-methods.md) · [Original 16 cases](assets/phase-2/replay.csv)

**Proposed procedure for testing only.** No recipient list, channel, threshold or public release power has been approved. Run replay with external delivery disabled. Any later delivery drill must use an isolated test environment, consenting test recipients and conspicuous test messages. Keep normal response arrangements intact.

The [updated product scope](../../CORE.md#warning-initiation-and-response) requires testing both a policy-authorized automatic live-camera warning and an independently verified current manual report entered by an authorized duty officer. Run both through the same release, freshness, recipient, acknowledgement, deduplication and audit checks. Verify that public and researcher accounts cannot initiate either path and that archive import, correction or reprocessing cannot dispatch.

## Separate evidence, incidents and delivery attempts

| Record | Stable identity and evidence | What can change |
| --- | --- | --- |
| Observation | Deployment, device boot session, capture sequence, original capture time and evidence reference | Corrections append a revision. A retry reuses the original ID. |
| Incident | One exposure under review, linked observations, risk and zone history | Owner, severity, acknowledgement, escalation, correction and closure |
| Release | Incident ID, revision, intended audience, purpose, language, approval and expiry | Superseded by a linked update or withdrawal |
| Delivery attempt | Release, recipient reference, channel, attempt ID and provider ID when available | Accepted, queued, sent, delivery evidence, rejected, unknown or expired |
| Human action | Authenticated actor, incident revision, action and time | Later decisions append history. A recorded acknowledgement alone cannot establish field arrival. |

Separate repeated transport packets from sightings of one crossing. Use an exact observation key for retries and an independent, reviewable rule for joining incidents by place, species group, time and exposure. Preserve conflicting evidence from adjacent cameras. Multiple tracks do not establish the same individual across cameras. A material change in direction evidence, exposed route or group size can reopen review during cooldown. Do not use the survey's 30-minute example to suppress warnings.

### Proposed control flow

1. **Acquire.** Record capture time, timezone, device clock health, boot ID and monotonic elapsed time where available. Store locally before transmitting. Report media write failures. Tag origin at a trusted ingress. Bulk uploads and historic imports stay in the survey stream even if their EXIF timestamps look current.
2. **Authenticate and reconcile.** Verify device identity, deployment interval, capture sequence and position revision. Preserve raw and corrected times. Reject unknown origins from automatic release. Flag clock resets, missing offsets and impossible future times. Request urgent operator attention for credible but uncertain hazards.
3. **Check remaining time.** Compute worst plausible age from corrected capture time and combined clock uncertainty. At every queue, retry and reconnect, require remaining time to exceed a conservative estimate of downstream work. An unknown bound is an uncertainty state. Never reset expiry on upload or broker reconnect.
4. **Review.** Apply [Phase 8 zone rules](phase-8-protocol.md) at capture and verify current routing authority. Show capture age, supporting evidence, uncertainty, occupancy of the exposed route if known and previous actions. A person in frame cannot establish trespass. Keep original images restricted. Low-confidence potential hazards deserve a separate urgent review lane.
5. **Assign and release.** One operator owns the incident until a named replacement accepts. Save the approved revision and pending delivery in one transaction. Send only to the approved audience. The release expires at the earlier of information expiry and the applicable decision cutoff for that use. Keep an incident open for human follow-up even when the initial message expires.
6. **Acknowledge and escalate.** Require explicit acceptance for the current revision by a currently authorized duty recipient. If no acceptance by the earlier of the locally agreed acknowledgement timeout and the point needed to leave fallback time, escalate through an available, approved route. If no useful time remains, mark the missed deadline and request manual reassessment. Avoid repeated automatic paging.
7. **Update and close.** Treat changed evidence as a new revision. Link corrections to recipients of the earlier message, including those with uncertain delivery, subject to current authorization. An authorized correction may remain necessary after initial expiry. Use a separate approval and lifetime. Log actions, outcomes and unresolved recipients. Silence or timeout cannot establish that an area is safe.

### Delivery guarantees and failure recovery

- Keep separate priority queues for current hazards, restricted review, maintenance and archive transfer. Reserve storage for new evidence and health records. Report backlog by oldest age and bytes. Pause archive traffic during a burst. Preserve gaps when storage fills. Test starvation of quieter stations.
- [MQTT 5](https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html) defines at-most-once, at-least-once and exactly-once protocol delivery. None guarantees a human decision. Check implementation limits. [AWS IoT Core](https://docs.aws.amazon.com/iot/latest/developerguide/mqtt.html), for example, lacks QoS 2. Use remaining lifetime for message expiry. Session retention serves a different purpose. Avoid retained live alarms on reconnect.
- For HTTPS, acknowledge only after durable intake. The device can retry with the same application key if a response is lost. Persist a unique release-recipient-channel key with an [outbox](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html). Redelivered work must consult that key. The external provider and local database do not share a transaction.
- If the provider accepted a request just before a timeout, record uncertain delivery and reconcile with provider IDs or supported idempotency controls. Do not assume blind repetition of a send is safe. Use bounded retries with randomized backoff for transient failures while time remains. Respect rate limits. Surface rejected templates and invalid recipients for correction. See [HTTP §9.2.2](https://www.rfc-editor.org/rfc/rfc9110#section-9.2.2) and [retry guidance](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/).
- Validate callback authenticity, deduplicate provider events, preserve raw status history under retention controls and prevent late callbacks from undoing human decisions. Protect credentials and avoid personal phone numbers or coordinates in logs. Store both device and server timestamps with clock uncertainty. Use local monotonic clocks for within-device durations.

## Channel-specific decisions

| Route | Evidence of success | Required safeguard |
| --- | --- | --- |
| In-app inbox and push | Server record, client fetch and explicit acceptance are separate | Fetch current state on open. [FCM](https://firebase.google.com/docs/cloud-messaging/customize-messages/setting-message-lifespan) can retain messages for weeks. TTL zero discards undeliverable immediate pushes. Set a remaining lifetime and validate the current revision on the device. |
| SMS | The [message resource](https://www.twilio.com/docs/messaging/api/message-resource) distinguishes carrier acceptance from confirmation of delivery where available | The provider queue validity period cannot recall an SMS already handed to a carrier. Include issue time, expiry and incident ID. Provide a separate acknowledgement path. |
| Telegram | [sendMessage](https://core.telegram.org/bots/api#sendmessage) returns a Message on success | A callback button requires identity, roster and revision checks. Persist the decision before confirming acceptance. A callback UI response alone has no ownership semantics. Test blocked bots and group membership changes. |
| Authorized phone or radio procedure | Named recipient repeats incident ID and decision, logged by operator | Confirm staffing, radio permissions, handset power and geographic independence. Failed handoff retains the original owner. |

### India and language checks

[TRAI guidance](https://www.trai.gov.in/advice-to-senders) explicitly covers bulk senders including government bodies. Confirm the actual sender, classification and route with the authorized entity and access provider. Check principal entity registration, header, content template, required IDs and applicable consent arrangements. Do not assume an emergency exemption. [Twilio's India guide](https://www.twilio.com/en-us/guidelines/in/sms) distinguishes domestic and international routes and lists no two-way SMS support for India. A proposed SMS reply workflow therefore needs a different verified route or an approved phone or app action.

The [two fictional messages](assets/phase-9/messages.csv) contain no contacts or coordinates. The English example uses 100 GSM-7 basic characters and fits one segment. The Malayalam example uses 112 UTF-16 code units and is estimated at two segments under [standard concatenation limits](https://www.twilio.com/docs/glossary/what-sms-character-limit). Check actual provider encoding, language review, variable substitutions, template matching, order, truncation and delivery on basic devices. Count billable segments across recipients, retries and corrections. Neither message is approved for operational use.

[CAP 1.2](https://docs.oasis-open.org/emergency/cap/v1.2/CAP-v1.2-os.html) provides a vocabulary for sender, identifier, issue time, status, scope, area, language, expiry and linked Update or Cancel messages. Keep exercise traffic isolated and explicitly designated Test. Preserve restricted spatial evidence outside broadly shared payloads. A standard format grants no authority to publish to [NDMA SACHET](https://sachet.ndma.gov.in/) or send public advisories. No integration was attempted.

## Field trial and acceptance

**Stage A — field inventory.** For each candidate station, record placement purpose, camera firmware, antenna, power, schedules, clock correction, trigger rate, link type and fallback. Obtain approvals for equipment, locations, data and staffing. Select representative sites across strong, marginal and absent coverage, including rejected installations. Test both ends of the route, including wherever duty handsets are actually used.

**Stage B — connectivity diary.** Use harmless uniquely identified test events across hours, wet and dry periods and shift changes. Log registration time, access technology, signal quality where exposed, bytes, retries, server acknowledgement, power use and end-device receipt. Record failed attempts, outage duration and highest queue age. Compare carriers at the same times. Check service after maintenance. Record gateway uplink and backhaul separately.

**Stage C — failure drills.** Run the [16 Phase 2 cases](assets/phase-2/replay.csv) and [additional offline gate examples](assets/phase-9/gates.csv). Force a restart after durable intake, a timeout after provider acceptance, callback reordering, double acknowledgement, stale zone revision, a dead gateway, battery depletion, archive replay, operator handover and recipient removal. Check audit trails and active ownership. Do not expose real incident addresses or call public emergency services.

**Stage D — supervised shadow comparison.** Keep normal practice active. Independently reconstruct eligible exposures using field reports and approved local evidence, including cases missed by the camera. Audit matched card contents and rejected triggers. A card audit cannot find animals that never triggered the sensor. Compare current and candidate decision times on the same exposures. Hold out entire stations and later periods for confirmation.

| Measure | Report alongside it |
| --- | --- |
| Timely decision fraction | Eligible exposures with an authorized decision before deadline / all independently verified eligible exposures. Include misses and non-response. List unknown deadlines separately. |
| End-to-end delay | Capture to ingest, review, provider, receipt, acceptance, decision and field action. Show median, p95 and tail observations with sample sizes and the missing or censored fraction. |
| False warning burden | Distinct adjudicated unwarranted incidents / active camera-nights. Report individual notifications, duplicate pages, unresolved outcomes and scheduled nights separately. Record the incident merge rule. |
| Operational availability | Scheduled time, verified camera operation, usable uplink time and end-to-end probe success. A missing heartbeat can mean device, power or network failure. |
| Resilience | Joint missed deadlines, oldest backlog, recovery time, lost observations and fallback cases that still produced a timely decision |
| Cost and workload | Staff minutes per shift, peak concurrent reviews, SIM and satellite fees, message segments, battery replacements and travel per serviced site |

Estimate uncertainty by resampling station or outage blocks, preserving common failures. Avoid counting correlated retries as independent alarms. Define minimum timely decisions, maximum misses, false warning workload and maintenance limits with officers before opening the evaluation set. Require zero archive dispatches, zero unauthorized recipients and traceable ownership in drills. Any violation stops promotion. A successful shadow test still cannot establish reduced injuries without a separate impact study.

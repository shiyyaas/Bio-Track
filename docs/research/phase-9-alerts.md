# Phase 9 · Real-time alerts and connectivity for BioTrack

**Decision** — Start with one supervised elephant-warning scenario at a forest fringe. Record the original evidence locally, move the smallest useful evidence first, and give one authorized operator responsibility for the incident. Keep historic imports out of dispatch. A station without a verified live path should appear as survey-only or degraded. Keep existing local warning arrangements in service throughout the pilot.

[Delivery and field protocol](phase-9-protocol.md) · [Research methods and replay](phase-9-methods.md) · [Source register](assets/phase-9/sources.csv)

The decision is whether a warning reaches somebody who can still act. This study adds Indian field evidence, delivery semantics and an offline timing experiment to the [Phase 2 response study](phase-2-conflict.md), [Phase 4 comparison](phase-4-competitors.md) and [Phase 8 zone tests](phase-8-protocol.md). No field network, live camera, operator or messaging service was tested.

## 1. Start with the action deadline

For each use case, agree on the earliest plausible exposure time, required action time and safety allowance with the division. The latest useful decision equals exposure time minus action time minus allowance. Record the **decision margin** as that deadline minus the observed decision time. A positive value indicates remaining time under those assumptions. If exposure time is unknown, report elapsed times without inventing a margin.

**Illustration.** An independently reconstructed exposure at 18:12, four minutes for protective action and one minute of allowance imply a decision before 18:07. A frame at 18:00 that reaches a phone at 18:01 leaves six minutes for review and decision. A decision at 18:08 misses the target even if every delivery status was successful. Reconstruct ranges when the time of exposure is uncertain. These times are invented.

**Product scope update:** [CORE.md](../../CORE.md#warning-initiation-and-response) requires both automatic policy-authorized live detection warnings and authorized manual duty-officer initiation from independently verified current evidence. Both use the same freshness, authorization, deduplication and incident lifecycle; archive imports cannot dispatch. This supervised pilot remains proposed and does not establish permission for live use.

A fixed camera observes a place at capture. It cannot establish the animal's current position, direction or speed. A zone match can initiate restricted review. Public warning requires separate authority, evidence and procedures.

## 2. What Indian deployments establish

A [Kerala ministerial account from May 2025](https://keralacalling.kerala.gov.in/human-wildlife-conflict-mitigation-a-comprehensive-approach/) describes a 24-hour state centre, 36 divisional centres and 28 Rapid Response Teams. These historical counts cannot select a current duty recipient. Confirm the present roster, escalation contacts, communications rules, languages, response authority and shift handover locally. [Kodagu](https://doi.org/10.3389/fcosc.2025.1640741) links telemetry, response teams, local messaging and radio. Community coordination is part of the warning chain.

### A closer look at Jhargram, West Bengal

The [February 2024 RESOLVE report for JICA and WBFD](https://www.jica.go.jp/about/dx/project/detail/__icsFiles/afieldfile/2024/04/30/JICA_WBFD_PoC_Final_Report_(Feb_2024)_vF_updated-10.03.2024.pdf) fills a timing gap left by the Phase 2 abstract review.

| Reported observation | Implication for Kerala |
| --- | --- |
| Mean alert transmission of 42 seconds, with over 60% of detections at night | Collect low-light and day measurements through to the recipient. A mean hides failures and long delays. |
| Mean response 18.23 minutes, SD 12.41 minutes, on occasions when teams responded | Include non-response and record the decision separately from arrival. The report's range equals the mean plus and minus one SD to rounding. Verify raw times before interpreting its extremes. |
| 23 of 30 units functional and transmitting at assessment. About seven needed battery replacement. | This is a snapshot of 76.7% of units. It cannot estimate uptime across the deployment. Inspect maintenance burden and never treat silence as a clear area. |
| 175 elephant alerts in the evaluation table. Roughly 70% of detections came from five sites. | Test simultaneous bursts at busy sites and audit quieter sites for missing triggers. |
| Selection considered cellular coverage. Two providers were used in response to difficult locations. | Record excluded sites and test shared failure modes before extrapolating to forest interiors. |
| High human traffic depleted batteries. Evaluating missed classifications required SD-card retrieval. | Budget power for all triggers, minimize human imagery and independently audit what stayed on the camera. |

The [subsequent West Bengal article](https://doi.org/10.1111/csp2.70186) reports 266 elephant events. Do not add this to the earlier report or assume the same observation period and event definition. Uncontrolled incident histories cannot isolate prevented injuries. The [Indian tiger study](https://doi.org/10.1093/biosci/biad076) reports about 30 seconds from trigger to smartphone app. Different species, sites and timing endpoints prevent ranking these deployments.

## 3. Which sites can support live warnings?

| Site condition | Candidate path to test | Failure that matters |
| --- | --- | --- |
| Reliable cellular uplink | Camera or edge gateway sends an authenticated event and a small review image. Original follows separately. | A connected modem can still have no usable upstream data. Measure server receipt with the field antenna and enclosure. |
| Intermittent or slow cellular | Durable local queue, small prioritized transfers, bounded retries, separately tested second carrier | Shared tower, power or backhaul can defeat both SIMs. Check handover and delayed uploads. |
| No camera signal but a reachable gateway | Local processing with permitted short-range link or LoRaWAN event metadata to a powered gateway | The gateway still needs a working onward link. Measure each hop and gateway outage separately. |
| Remote site with feasible sky view | Authorized satellite metadata trial with store-and-forward | Canopy, terrain, antenna orientation, subscription and regulatory conditions may rule it out. |
| No measured path meeting the deadline | Offline survey and locally agreed human reporting | Never advertise immediate coverage. A restored connection cannot restore lost warning time. |

**Cellular evidence.** [TRAI's February 2025 tests, Annexure A](https://www.trai.gov.in/sites/default/files/2025-04/PR_No.26of2025.pdf) report average dynamic uploads of 6.36 and 5.73 Mbps for BSNL and VIL on 4G/3G and 25.59 and 24.08 Mbps for Airtel and RJIL on 4G/5G in Alappuzha city and backwaters. The route, devices and radio modes differ from a stationary forest camera. No Wayanad, Munnar, Silent Valley or Periyar link budget follows from these figures.

**Camera compatibility.** [AddaxAI Connect](https://connect.addaxai.com/camera-requirements/) describes camera profiles, FTPS and a SPARROW HTTPS path. [Nightjar](https://nightjar.tech/faq) qualifies its timing by cellular coverage. Check actual firmware, capture-time retention, resend behaviour and server choice. A camera locked to a vendor app may require a supported integration. A camera capable only of full-image upload needs a different field test from an edge classifier.

**Low-power radio.** [LoRaWAN](https://www.thethingsnetwork.org/docs/lorawan/architecture/) normally connects end devices to gateways and a network server. It does not automatically create a self-routing mesh. [Class A](https://www.thethingsnetwork.org/docs/lorawan/classes/) opens two receive windows after uplink. An arbitrary immediate downlink cannot be assumed. Start with compact identifiers, age, broad taxon, uncertainty and health. Keep a private deployment lookup at the receiver. Check the regional data-rate payload limit including protocol overhead, contention, retries and airtime. The replay's 500-byte object is an IP example, not a proposed single LoRaWAN frame. A [review of LoRa image transfer](https://pmc.ncbi.nlm.nih.gov/articles/PMC13608189/) describes throughput and energy limitations. Verify current Indian spectrum, equipment, installation and service permissions before transmission. A regional channel plan is insufficient authorization.

**Satellite evidence.** [Whytock et al.](https://doi.org/10.1111/2041-210X.14036) report a median 7.35 minutes from image capture to alert in tests involving the Netherlands and Gabon. Poor placement produced outliers of five days or more when the system could not connect. Their system sent labels and metadata. This is a reason to measure tails, expiry and site suitability, not a Kerala latency forecast.

## 4. What happens when the link comes back?

We replayed 60 fictional, independent positive observations through one shared uplink. Each arrived one minute apart. A five-second processing step preceded upload. We reserved 40 seconds after ingestion and required completion strictly before 120 seconds from capture in this example. No action, classification or message receipt was simulated. A timely upload is only an opportunity for a decision.

![Synthetic timeline showing an outage and delayed uploads under four queue strategies](assets/phase-9/queue.svg)

[48 scenarios](assets/phase-9/scenarios.csv) · [Per-event traces at both speeds](assets/phase-9/trace.csv) · [Replay code](assets/phase-9/replay.py). The figure uses 128 kb/s. A ten-minute outage starts at minute 15. Each tile represents one event by capture time.

| 120-second example, 600-second outage | 32 kb/s with time left | 128 kb/s with time left |
| --- | ---: | ---: |
| 300 kB image, send in order | 0/60 | 46/60 |
| 300 kB image, remove stale work | 0/60 | 51/60 |
| 30 kB preview, remove stale work | 51/60 | 51/60 |
| 500 B metadata, remove stale work | 51/60 | 51/60 |

At 32 kb/s a 300 kB image needs 75 seconds even on an otherwise empty link. Five seconds of processing and 40 downstream seconds consume the full 120-second budget. A continuous image every minute also exceeds link capacity. At 128 kb/s, removing stale work restores five decision opportunities. Nine captures remain too old. The last capture during the outage is only 60 seconds old at reconnect and can still qualify. A rule that discards everything buffered would lose it.

**Trade-off.** A preview and a metadata-only message can arrive equally often within the deadline yet support different decisions. Check what reviewers can identify from the preview, especially partial elephants, dark IR frames, mixed herds and people. If evidence is insufficient, keep the observation uncertain and request more evidence. Retain the original under the approved retention policy.

## 5. Can two channels fail together?

![Illustrative joint missed-deadline risk for two channels with a shared dependency](assets/phase-9/shared.svg)

[Probability table](assets/phase-9/shared.csv). Suppose a shared dependency fails during 10% of opportunities. When it works, channels A and B independently miss 10% and 20%. Multiplying their overall miss rates suggests 5.32% joint misses. Accounting for the shared dependency gives **11.8%**. These are invented probabilities.

Telegram and app push may depend on the same handset, power and data connection. SMS can help when packet data fails, but the recipient may still lack cellular service. None of those cloud routes can recover an observation that never left the forest. Record joint failures directly. Test a separately powered, authorized local fallback where available.

**Pilot decision.** Compare ordinary procedure with a shadow feed and an existing connected-camera integration before building a new service. Promote a site only if independently verified opportunities reach authorized decisions within the agreed deadline, workload is manageable, sensitive information remains restricted and failure handling passes the [field protocol](phase-9-protocol.md). Keep the remainder visibly degraded or survey-only.

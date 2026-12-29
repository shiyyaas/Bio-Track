# Phase 2 · Can a warning arrive while action is still possible?

[Study](phase-2-conflict.md) · [Evidence](phase-2-methods.md) · [Sources](assets/phase-2/sources.csv)

Proposed evaluation for [Kerala](phase-2-conflict.md). This is a simulation design. No system was deployed, nobody was contacted and no latency or accuracy was measured.

## Walk through a decision before configuring alerts

Ask the division to reconstruct one recent encounter, one unnecessary alert and one incident discovered too late. Use redacted case histories. Ask a community representative separately what they heard, understood and could realistically do. Document disagreements between official receipt and local understanding.

| Participant | Questions that change the design |
| --- | --- |
| Duty officer | Who receives each signal, owns verification at shift change and can correct an advisory? What happens across a divisional boundary? |
| RRT and field staff | Which decision changes with extra notice? How long does action take? Which channels survive outages? |
| Residents, plantation workers and volunteers | Which languages, audio or visual formats and hours work? Who is missed by phone-only notices? What creates panic or attracts crowds? |
| Camera and network staff | How are clocks corrected, outages detected and stored files identified after reconnect? Can a test event be isolated from production? |
| Ecologist and data steward | Which animal behaviours are uncertain? What imagery may be retained, who can view it and when should it be deleted? |

## Proposed flow for a closed exercise

```mermaid
flowchart TD
  A[Camera or community report] --> B{Live source and trustworthy time?}
  B -->|Historical| C[Archive only]
  B -->|Unknown| D[Restricted review of source and clock]
  B -->|Yes| E{Still actionable?}
  E -->|Expired| F[Record delay and request fresh evidence]
  E -->|Possibly| G[Link reports and assess exposure]
  G --> H[Duty officer verifies or rejects]
  H -->|Verified test case| I[Route to test recipient]
  H -->|Rejected or unresolved| J[Log reason and follow-up]
  I --> K{Acknowledged?}
  K -->|No| L[Exercise alternate channel and record failure]
  K -->|Yes| M[Record decision and action time]
  L --> N[Reconcile outcome and corrections]
  M --> N
```

The diagram describes a BioTrack proposal. Keep every route isolated from public and operational contacts. A real concern discovered in fieldwork remains subject to existing local procedures.

**Geofencing.** Version each zone by responsible division, validity period and intended action. Intersect the station's location uncertainty with the boundary. A camera inside a buffer confirms the camera location only. A single detection cannot prove crossing direction. Review ambiguous boundaries and conflicting evidence. Do not infer a universal radius from elephant speed. A useful zone depends on terrain, visibility, routes, occupancy and achievable response time.

**Incident updates.** Preserve the source ID, original and corrected capture time, uncertainty, location precision, model version, review decision, audience and event history. Use a stable ID for retrying a message. Group probable duplicates for review by place, time and species. A new route, direction, audience or severity can require an update even within a quiet period. Expiration means information is old. Only authorized local procedures can establish an all-clear.

**Communications.** Compare an operator dashboard, SMS, mobile data messaging and an approved independent channel such as radio where available. Two apps sharing one failed network offer little redundancy. Test battery loss, no signal, queue recovery, unread messages and clock resets. Start with Malayalam and other locally requested languages, test comprehension and protect exact coordinates. Include a test marker, broad area, observation time, uncertainty, expiry, case reference, authorized instruction and correction route. Never circulate identifying images or direct residents to investigate.

## Worked timing example

Assume a hypothetical exposure at 18:12 and a protective action requiring four minutes. The latest useful decision time is 18:08. A camera captures at 18:00, an app displays at 18:00:30 and the operator acknowledges at 18:09. Even with 30-second delivery the acknowledgement misses the decision deadline by one minute. These times are illustrative. For actual reviews record uncertainty and leave the deadline unknown when it cannot be supported.

Record capture, ingestion, classification, verification, send, receipt, acknowledgement, decision, action and closure separately. Measure **decision margin = exposure time − required action duration − decision time**. A positive margin indicates time available under those assumptions. It cannot prove an injury was avoided. If intervention changes exposure, record that uncertainty rather than inventing a counterfactual.

## Evaluation design

1. **Replay** the [16 synthetic scenarios](assets/phase-2/replay.csv) with a test-only address book and disabled external delivery. Record expected and observed transitions. Any historical dispatch, privacy leak or unapproved recipient blocks progression.
2. **Shadow evaluation** with permission. Compare ordinary practice with candidate alerts on the same eligible cases. Keep responders' normal process intact. Use independently documented patrol or observer evidence, plus review of unflagged intervals. Separate evidence collected because an alert fired. Reconcile reports without seeing the system score where feasible.
3. **Define denominators in advance.** Specify a target exposure, observation area, time window, duplicate rule and action deadline before scoring. Hold out complete sites and later periods. Cover daylight, infrared, wet and dry conditions, occlusion, herd versus solitary encounters and connectivity classes. Document any unobserved strata.
4. **Estimate uncertainty.** Report raw counts, unknown outcomes, outages and confidence intervals accounting for clustering by site or incident. Compare decision margins within cases. Include missed transmissions in the failure count. Choose sample size from agreed tolerable misses and pilot variability.
5. **Review with local authorities and communities.** Agree on limits for misses, false pages per shift, response delays and acceptable coverage before a supervised trial. If time margins are routinely negative, reconsider camera placement or the action being supported. Do not compensate by bypassing verification.

| Measure | Calculation and interpretation |
| --- | --- |
| End-to-end timely coverage | Independently confirmed eligible exposures with timely verified decisions / all such exposures with known deadlines, including missed triggers and outages. Report missing deadlines separately. |
| Warning precision | Confirmed actionable warnings / adjudicated warnings. Show unresolved warnings separately. Successful prevention can leave no damage. |
| Operational burden | False pages per staffed shift, duplicate pages per incident and reviewer minutes. Also report false pages per 100 active station-nights with downtime and grouping rules. |
| Reliability | End-to-end completion fraction, median and 95th percentile latency among completed events, and counts of failures by stage. |
| Reach and impact | Separately record receipt, comprehension, feasible action, injuries, property losses and wildlife harm. Compare with matched sites and seasons if separately authorized. |

A decline in recorded harm after deployment could reflect exposure, crop cycles, patrol changes, infrastructure or reporting access. A stronger impact study would compare pre/post change with comparable areas continuing ordinary care, check baseline trends and document concurrent interventions. Never withhold existing warnings.

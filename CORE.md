# BioTrack

**Automated Biodiversity Monitoring and Spatial Wildlife Analytics for Kerala**

BioTrack will help researchers and the Kerala Forest Department use the same camera traps for two purposes. Researchers can turn months of footage into verified wildlife records. Rapid Response Teams (RRTs) can receive early warnings when connected cameras detect wildlife near settlements.

## Why Kerala needs it

Swaying foliage and monsoon rain trigger cameras even when no animal is present. Reviewing these empty frames takes time away from studying wildlife. At the forest fringe, waiting for someone to retrieve a memory card can also mean missing the chance to respond to an elephant encounter.

BioTrack will support both offline surveys and live monitoring across the Western Ghats, including Wayanad, Munnar, Silent Valley and Periyar.

## From footage to action

1. **Register the camera.** Record its location, forest division, deployment dates and downtime. Accept bulk uploads from memory cards and incoming footage from connected cameras.
2. **Filter triggers.** Identify likely blank frames, duplicate files, animals, people and vehicles in daytime and infrared footage. Keep uncertain frames available for review.
3. **Track animals.** Follow each animal through a video burst to avoid counting it once per frame. A track identifies an animal only within that sequence.
4. **Identify species.** Prioritize regional mammals and birds such as lion-tailed macaques, Nilgiri tahr and Malabar grey hornbills, alongside elephants, tigers, leopards and wild boar. Allow unknown species and route uncertain predictions to human reviewers.
5. **Record the encounter.** Link the original media, count, confidence and review history to the capture time and location. Use embedded metadata where available and the registered deployment location when GPS is missing. Flag unresolved metadata for correction.
6. **Map and respond.** Show observations on a map, calculate survey metrics and evaluate recent live detections against local alert rules. Historical uploads must never trigger emergency notifications.

## Two uses for one encounter

Suppose a connected camera in Wayanad records three elephants crossing its field of view near a village.

- **For research**, the record preserves the count of three. If the burst qualifies as one independent encounter under the survey rules, it contributes one event to the elephant detection rate.
- **For response**, a fresh detection inside a designated buffer can trigger a GPS-tagged warning to the local RRT. Repeated frames update the incident without sending a new warning for every image. Responders can acknowledge, escalate and resolve it.

The camera coordinates indicate where the sighting occurred. The animals may have moved since capture.

## Operating principle

BioTrack runs on infrastructure the Forest Department or an approved research partner controls. The core capture, review, analysis and alert path must work without a government portal or third-party hosted API. External services are optional adapters behind a local interface, never a prerequisite for processing or for the research record. SMS and messaging gateways may remain external, but the alert queue, acknowledgement and audit trail stay local.

Adopt open standards and reusable open-source components where their licences permit modification and redistribution. Do not rebuild a capability that can be legally reused.

## First release

| Module | Core capabilities |
| --- | --- |
| Dashboard | Recent sightings, processing progress, camera health, pending reviews and open alerts |
| Camera management | Deployment history, maintenance, last contact and available battery and storage readings |
| Media processing | Bulk image and video imports, offline processing, metadata correction and retries |
| Wildlife detection | Blank filtering, bounding boxes, tracking and counts |
| Species identification | Regional species predictions, confidence scores and unknown categories |
| Human verification | Correct labels, counts and bounding boxes, retain review history and export corrections |
| Observation gallery | Search media by species, date, camera, location and verification status |
| GIS map | Explore sightings, hotspots, potential corridors and historical playback, and draw buffer zones |
| Ecological analytics | Compare species richness, diversity, accumulation curves, hourly activity and seasonal trends across sites |
| Conflict management | Assess risk using species, group size, proximity to settlements and locally agreed rules |
| Alerts and incidents | In-app, SMS and Telegram warnings, duplicate suppression, acknowledgement, escalation and resolution |
| Species encyclopedia | Common, Malayalam and scientific names, habitat, conservation status and local sighting history |
| Reports and exports | Survey and incident reports, spreadsheets, spatial data and standardized camera-trap records |
| Access control | Three tiers: forest administrator, approved researcher, student or public. Project-scoped raw media, sensitive-species coordinates masked, every access logged |
| Deployment | Self-hosted services on department or partner infrastructure, offline-capable core, optional SMS and messaging adapters |
| Settings | Confidence thresholds, encounter intervals, recipients, retention and sensitive location protection |

## Interpreting results

- Calculate the **Relative Abundance Index (RAI)** for each species as independent encounters × 100 / active camera-trap nights. Exclude downtime and report the encounter interval and sampling effort alongside the result. RAI measures detection frequency and cannot establish population size on its own.
- Treat mapped corridors as hypotheses for field verification. Protect precise locations of sensitive species in shared maps and exports.
- Flag human presence in restricted areas for review. A camera image alone cannot establish authorization or intent.

## Future work

Individual animal re-identification, population estimation, bioacoustic monitoring, remote sensor networks, satellite connectivity, drone monitoring and predictive corridor forecasting are deferred. Technology choices remain open.

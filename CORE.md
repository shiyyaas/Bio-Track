# BioTrack

**Automated Biodiversity Monitoring and Spatial Wildlife Analytics for Kerala**

BioTrack is a research-first wildlife monitoring, biodiversity analytics and learning platform for Kerala, with early warning as an additional operational capability. It turns camera-trap footage into verified wildlife records, species knowledge, interactive graphs, maps, datasets and reports. The Kerala Forest Department manages the platform and can use the same observations to issue automatic or manual early warnings to authorized Rapid Response Teams (RRTs). Students and the public can explore approved educational information; approved researchers can carry out deeper analysis.

The core workflow is **camera → AI analysis → research and learning + early warning**.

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

## Users, access and deployment

BioTrack is one platform under Forest Department administration, with three access levels and separate interfaces. The proposed deployment is hybrid: an authorized central installation hosts private operational records and approved research data, while a public web interface exposes only separately approved educational information. Forest offices and connected-camera gateways may buffer and process media offline and synchronize with the central installation. Public availability does not imply public access to the underlying server, cameras, media or database.

| Capability | Forest Department (admin) | Approved researcher | Students / public |
| --- | --- | --- | --- |
| Species encyclopedia, habitat and conservation information | All | Approved information | Published information |
| Basic statistics, charts and generalized maps | All | Approved information | Published summaries |
| Advanced wildlife analytics, interactive graphs, filters, comparisons and GIS | All | Approved research scope | Basic educational views only |
| Historical observations, gallery and wildlife datasets | Authorized records | Approved research records and cleared media | Published examples only |
| Research reports, dataset and spatial exports | Authorized exports | Approved research exports | Published summaries only |
| Camera registration, deployment, live health and device management | Yes | No | No |
| Historical media import, offline processing, review and corrections | All authorized projects | Own approved project; archive-only | No |
| Redacted, historical incident context relevant to a research project | Authorized records | Approved project context, read-only | No |
| Live monitoring and operational risk zones | Yes | No | No |
| Automatic and manual warnings, acknowledgement, escalation and incident resolution | Yes | No | No |
| Researcher approval, access management, publication and system settings | Yes | No | No |
| Account registration | Managed staff accounts | Self-register and apply for approval | Self-register for limited public account |

- **Forest Department (admin):** Manages cameras, media, AI review, species records, survey analytics, risk rules, warnings, incidents, researchers and system configuration. Assign named staff appropriate administrative or duty permissions; department-wide access does not mean every individual may dispatch or export restricted records.
- **Approved researcher:** Registers and submits an access request with institutional affiliation, research purpose and requested data scope. A Forest Department administrator approves or rejects the application locally. When a REACH research permit exists, a researcher may provide its reference for authorized verification; REACH integration or a live external API is never prerequisite. Pending, rejected, expired or revoked accounts have no researcher access. Approved researchers can investigate species, browse cleared historical data, filter and compare observations, explore ecological graphs and maps, generate reports and export permitted research data. Approved researchers may import and process permitted historical footage, review and correct their own approved project records and view redacted historical incident context relevant to that project. They cannot access live camera feeds or operational incident details, release or manage warnings, operate cameras, alter risk policies or administer the system. All research imports remain archive-only.
- **Students / public:** Published species information, basic biodiversity statistics, educational charts, generalized maps and curated learning material remain openly readable. Students and public users may self-register for a limited public account, with no researcher or operational privileges. No raw datasets, restricted footage, exact camera locations, live monitoring or alerts administration.

### Data and publication safeguards

Enforce authorization on the server for every API, record, media download, map layer and export; hiding buttons is not access control. Keep original footage, staff details, precise camera locations, endangered-species locations, incident records and operational settings private. Research access is scoped to approved projects and purposes; approved historical incident context must be redacted, read-only and limited to the project, and must not include live risk locations, response details or identities. Precise sensitive locations or identifiable material require separate authorization. Publish only disclosure-reviewed, generalized and where appropriate delayed aggregates or cleared examples. Use approved snapshots, suppress revealing small groups, remove identifying metadata and prevent repeated filtering or exports from reconstructing restricted locations. Log approvals, access changes, exports, publications and warning actions. Support access expiration and revocation.

## First release

| Module | Core capabilities |
| --- | --- |
| Dashboard | Role-specific dashboards: public educational summaries, approved research analytics, and admin sightings, processing, camera health, reviews and open alerts |
| Camera management | Deployment history, maintenance, last contact and available battery and storage readings |
| Media processing | Bulk image and video imports, offline processing, metadata correction and retries |
| Wildlife detection | Blank filtering, bounding boxes, tracking and counts |
| Species identification | Regional species predictions, confidence scores and unknown categories |
| Human verification | Correct labels, counts and bounding boxes, retain review history and export corrections |
| Observation gallery | Search media by species, date, camera, location and verification status |
| GIS map | Explore sightings, hotspots, potential corridors and historical playback, and draw buffer zones |
| Ecological analytics | Compare species richness, diversity, accumulation curves, hourly activity and seasonal trends across sites |
| Conflict management | Assess risk using species, group size, proximity to settlements and locally agreed rules |
| Alerts and incidents | Department-only automatic and manual warnings, in-app, SMS and Telegram delivery, duplicate suppression, acknowledgement, escalation and resolution |
| Species encyclopedia | Common, Malayalam and scientific names, habitat, conservation status and local sighting history |
| Reports and exports | Survey and incident reports, spreadsheets, spatial data and standardized camera-trap records |
| Settings | Confidence thresholds, encounter intervals, recipients, retention and sensitive location protection |
| Access and researcher approval | Limited public self-registration, local researcher applications and administrative approval/rejection, optional research-permit reference, scoped researcher imports/review, publication review, revocation and audit history |
| Deployment | Hybrid: central private installation plus offline edge buffers; self-hosted services on department or partner infrastructure; optional SMS and messaging adapters |

## Warning initiation and response

- **Automatic:** A fresh authenticated live-camera detection is evaluated against department-approved species, confidence, group size, zone, freshness and escalation rules. An eligible incident may generate an automatic warning under an explicitly authorized policy; uncertain or unapproved cases enter the duty review queue. Stale observations, archived footage, imports, reprocessing and research activity cannot trigger dispatch.
- **Manual:** An authorized Forest Department duty officer can initiate a warning from the operational incident workspace based on independently verified, current evidence. Record the evidence source and time, location or zone, risk assessment, reason, sender, affected recipients and expiry. Manual initiation does not bypass access checks, freshness, duplicate suppression or audit requirements; a historical image alone cannot justify an emergency warning.
- **Shared lifecycle:** Both paths use the same incident ownership, approved recipients and delivery channels, acknowledgement, escalation, correction, cancellation, resolution and audit trail. Keep warnings disabled or restricted to consenting test recipients while validating the system; real dispatch requires department authorization and successful field validation.

## Interpreting results

- Calculate the **Relative Abundance Index (RAI)** for each species as independent encounters × 100 / active camera-trap nights. Exclude downtime and report the encounter interval and sampling effort alongside the result. RAI measures detection frequency and cannot establish population size on its own.
- Treat mapped corridors as hypotheses for field verification. Protect precise locations of sensitive species in shared maps and exports.
- Flag human presence in restricted areas for review. A camera image alone cannot establish authorization or intent.

## Future work

Individual animal re-identification, population estimation, bioacoustic monitoring, remote sensor networks, satellite connectivity, drone monitoring and predictive corridor forecasting are deferred. Technology choices remain open.

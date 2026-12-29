# Phase 4 · Kerala wildlife monitoring, analytics and early-warning systems

[Evidence and search log](phase-4-kerala-methods.md) · [System inventory](assets/phase-4-kerala/inventory.csv) · [Early-warning matrix](assets/phase-4-kerala/early-warning-matrix.csv) · [Research matrix](assets/phase-4-kerala/research-matrix.csv) · [BioTrack decisions](assets/phase-4-kerala/biotrack-matrix.csv) · [Workflow data](assets/phase-4-kerala/workflow-steps.csv) · [Global Phase 4](phase-4-competitors.md)

**Decision** — Kerala already has substantial early-warning infrastructure. Investigate the under-served layer of effort-aware camera-trap research analytics and tiered access. Reuse legally downloadable components for BioTrack's independent self-hosted research and manual/automatic warning workflows; government-system interoperability is optional and permission-dependent.

**Reconciliation note (29 December 2026).** Restored from the OpenHands Phase 4b study at commit [fbc1250](https://github.com/shiyyaas/Bio-Track/commit/fbc1250f95e2e4ec7d03f217b2c8f3c888eca606). The [initial inventory](phase-4-kerala-solutions.md) remains available. Findings, sources and original comparison assets are preserved; the integration recommendations below were made before [Phase 15](phase-15-reuse.md) established that no legally reusable public source was found for the Kerala government systems. Treat references to connecting, SSO or APIs as optional future, permission-dependent interoperability, never a requirement or a confirmed interface. Where the text describes a gap as absolute, read it as no publicly documented equivalent found; internal systems may exist. CORE.md is authoritative for access and independent warnings.

No restricted system was accessed, no API or memorandum of understanding was tested, and no field performance was measured. Every count below is a reported snapshot, not a verified inventory. The study is a desk review dated 29 December 2026.

## How to read the evidence

| Tag | Meaning |
| --- | --- |
| **V** | Verified in a primary source: an official portal, an official document or an app listing. |
| **R** | Reported by a credible news outlet, partner organisation or vendor, but not independently checked. |
| **I** | Inferred from two or more sources; the inference is named in the text. |
| **U** | Unknown or not publicly documented. Absence of evidence, not evidence of absence. |

Source IDs (S1–S41) resolve in [sources.csv](assets/phase-4-kerala/sources.csv).

## 1. Executive summary

- Kerala runs **at least twenty relevant systems** across six layers: prevention, detection, response, incident records, research permits, and biodiversity or spatial records. They are not one platform.
- **Early warning is not a gap.** WildWatch, the 24/7 call centre, Mission Real-Time Monitoring, local AI cameras at Mankulam, the Pulpally fence and the Vadasserikkara plan already cover detection, verification, dispatch and closure. A new entrant should integrate, not compete.
- **Research analytics is the gap.** No Kerala system found turns a camera-trap archive into effort-aware metrics (relative abundance, occupancy), a reviewable species record, and a researcher dashboard. M-STrIPES records patrols and signs; it is explicitly not a population estimator. HAWK records offences. BIOMIS records People's Biodiversity Registers. REACH issues permits.
- **The three access levels are a gap.** HAWK is staff-only, BIOMIS is public, REACH is researcher-and-officer. No system found offers administrator, approved-researcher and student-or-public tiers over camera-trap data.
- **Sensitive-location protection is a live problem.** The Forest Department is already removing illegally geo-tagged forest locations from online maps. A research platform that publishes precise coordinates would make that worse.
- **Recommendation mix:** 7 Integrate, 12 Build, 1 Adopt, 5 Defer, 5 Avoid. The single most important integration is WildWatch plus the call centre for incident hand-off; the single most important build is the camera-trap analytics core.

## 2. The landscape

Kerala's wildlife technology is layered. Each layer has a different owner, user and legal basis.

| Layer | Job | Systems found | Evidence |
| --- | --- | --- | --- |
| Policy and mission | Set direction and accountability | Mission Real-Time Monitoring; the ten or twelve conflict missions; state-specific disaster declaration | R (S1, S2, S3) |
| Detection and early warning | Notice an animal near people | WildWatch reports; Mission RTM AI cameras; Mankulam; Pulpally; Vadasserikkara; ANIDERS | R (S3–S9) |
| Transport and edge | Move a detection out of the forest | LoRaWAN, SIM, WiFi, Telegram, SMS, local alarms | R (S3, S5, S7) |
| Verification and response | Decide and dispatch | FDEOC, RRT, range offices, task forces, call centre | R (S9, S10) |
| Incident, offence and mortality | Keep a statutory record | HAWK, SHIKRA, WAMAF, ONAG | V/R (S11–S15) |
| Research and permits | Approve and record studies | REACH | V (S16) |
| Biodiversity and spatial records | Store species and place | BIOMIS and E-PBR, Kerala GeoPortal, GRMS-RIDS-GIS | V/R (S18–S22) |
| Adjacent state services | Deliver related work | M-STrIPES, SARPA, Varudai, TIMBER family | V/R (S23, S31–S33, S39) |

### What is actually joined up

- **HAWK to the judiciary** is verified: HAWK submits offence records to the District Court Management System through an API (S11, S12).
- **WildWatch to the call centre and field offices** is reported: the call centre forwards requests through WildWatch to the DFEOC, RRT or range office (S10).
- **Mission Real-Time Monitoring to a vendor pilot** is reported: a Tata Motors memorandum covers AI cameras, on-site analytics and LoRaWAN alerts (S3).
- **Everything else is a silo.** No public API was verified for WildWatch, Mission RTM, SHIKRA, ONAG, the GeoPortal or BIOMIS. No shared identifier was found linking a research observation to an incident, an offence or a mortality record. That absence is a finding, not a defect in the sources.

## 3. Project profiles

### 3.1 Mission Real-Time Monitoring

| Field | Finding |
| --- | --- |
| Objective | Track elephant passages and regular wildlife routes across divisions so preventive action precedes conflict (S1, S2). |
| Owner and developers | Kerala Forest Department. Nodal officer named in February 2025 (S2). Tata Motors signed a memorandum in January 2026 (S3). |
| Status | Active mission; the vendor pilot is announced, not evaluated (S3). |
| Users and access | Internal: field staff, RRTs, control rooms. No public interface. |
| Documented features | Continuous monitoring; AI cameras; on-site video analytics; LoRaWAN transmission; alerts; ambition to add species (S3). |
| Workflow and UI | Not publicly documented. |
| Technology | AI cameras, on-site analytics, LoRaWAN (S3). |
| AI models and data | Model, training data, label set and accuracy are not published (U). |
| Camera and edge | On-camera or on-site analytics is reported; hardware is not specified (R). |
| Hosting | Not documented (U). |
| APIs and exports | Not documented (U). |
| Cost and licence | Government-funded; no figure published (U). |
| Limitations | Coverage, latency, uptime and false-alarm rate are unpublished. The mission count is inconsistent: ten missions in February 2025 (S2), twelve in January 2026 (S3). |
| Evidence | R (S1, S2, S3). |

### 3.2 WildWatch

| Field | Finding |
| --- | --- |
| Objective | Let the public report wildlife in human-inhabited areas and route verified incidents to the right field office (S9, S10). |
| Owner and developers | Kerala Forest Department. Developed by Leopard Tech Labs under Forest-PLUS 3.0, a MoEFCC–USAID programme (S9). |
| Status | Trial in five districts in January 2025; used by the call centre by June 2026 (S9, S10). |
| Users and access | Public reporters; FDEOC; RRT; range office. Public notifications about ongoing incidents are disabled (S9). |
| Documented features | GPS-tagged photo reports; threat questionnaire; multi-level verification; duplicate cross-check; ongoing-to-completed status; SMS and phone fallback (S9). |
| Workflow and UI | Report → questionnaire → verification → high-priority relay to RRT and divisions → status tracking (R, S9). |
| Technology | Mobile app and GIS; stack not published (U). |
| AI models and data | No species model documented. Risk is rule-based questioning, not vision (R). |
| Camera and edge | Uses the reporter's phone camera; no camera-trap integration documented (U). |
| Hosting | Not documented (U). |
| APIs and exports | Not documented (U). |
| Cost and licence | Government-funded; terms not published (U). |
| Limitations | No measured false-alarm, response-time or coverage figures. Report quality depends on the public. Public alerting is deliberately off. |
| Evidence | R (S9, S10). |

### 3.3 Forest Call Centre, DFEOC and RRT

| Field | Finding |
| --- | --- |
| Objective | One number for the public, and a standing response structure for wildlife emergencies (S10, S1). |
| Owner and developers | Kerala Forest Department. |
| Status | Call centre launched June 2026 on 1800-425-4733; the department says it will move to a short code (S10). DFEOC and RRTs are operational (R). |
| Users and access | Public callers; field offices; RRTs. |
| Documented features | Information, wildlife-presence reports and removal requests; SMS status tracking; routing to WildWatch, DFEOC, RRT or range; solar-fence reporting portal; 48-hour inspection-gap alert (S10). |
| Workflow and UI | Call → dedicated portal → SMS ticket → WildWatch to DFEOC, RRT or range (S10). |
| Technology | Telephony, portal and dashboard (R). |
| AI models and data | None documented (U). |
| Camera and edge | Not applicable. |
| Hosting | Not documented (U). |
| APIs and exports | Not documented (U). |
| Cost and licence | Government. |
| Limitations | No service level, call volume or outcome data. Team counts are inconsistent: 28 RRTs (S1), 29 (S2), or 36 districts and 25 satellite RRTs (S36). |
| Evidence | R (S1, S2, S10, S36). |

### 3.4 HAWK, SHIKRA, WAMAF and ONAG

These four are often conflated. They are different records with different legal purposes.

| Field | HAWK | SHIKRA | WAMAF | ONAG |
| --- | --- | --- | --- | --- |
| Purpose | Offence and case management from report to court (S11, S12) | Wildlife mortality and case module (S14) | Mortality audit framework (S15) | Wildlife-death dashboard (S1, S35) |
| Owner | KFD with Wildlife Trust of India and NTT Data | KFD, within the HAWK ecosystem | KFD | KFD |
| Status | Mandatory from August 2020; court integration June 2026 (S11–S13) | Login-only portal observed 2026 (S14) | Pilot; statewide from 15 April (S15) | Reported operational; no public portal found (S1, S35) |
| Users | Authorised staff; judiciary through DCMS | KFD staff | KFD, veterinarians, experts | KFD |
| Documented features | Offence registration, Form I and II, arrest and remand, case diary, 61A, compounding, dashboards, checkposts, letters, digital library, mobile app, Aadhaar eSign, five administrative levels (S11) | Mortality case management; access and action monitoring (S14) | Necropsy, forensic review, independent review, digital reporting (S15) | Registers and analyses wildlife deaths (S1) |
| Technology | Web and mobile, DCMS API, CERT-In certified, two-factor sign-in (S11) | Web, login (S14) | Digital reporting (R) | Dashboard (R) |
| AI and data | No species AI documented; rule and schedule selection (U) | Not documented | Not documented | Not documented |
| Limitations | Enforcement only; not research; not public | Features behind login | Outcomes unpublished | Public interface and overlap with SHIKRA unverified |
| Evidence | V (S11, S12), R (S13) | V (portal), U (features) | R (S15) | R/U (S1, S35) |

**Interpretation.** HAWK is the strongest digital system in the set: it has a statutory record, an audit trail, e-signature, court integration and security certification. It is also the least relevant to research analytics. BioTrack should hand off to it, never copy it.

### 3.5 Pulpally AI-assisted wildlife fence

| Field | Finding |
| --- | --- |
| Objective | Stop elephants entering habitation along a vulnerable stretch in South Wayanad (S4). |
| Owner and developers | KFD South Wayanad; Centre for Management Development as expert agency (S4). |
| Status | Trial success claimed; expansion to 10 km announced; completion by 31 March in the report (S4). |
| Users and access | KFD and local communities; alarms, not an app. |
| Documented features | Solar cameras; smart fence of railway girders, elastic ropes and ladders; detection within 100 m; alarms; thermal and long-range laser infrared cameras; 12-foot fence (S4). |
| Technology | AI cameras, thermal and laser IR, physical fence, alarms (R). |
| AI models and data | Not published (U). |
| Camera and edge | Yes, on-site detection (R). |
| Hosting, APIs, exports | Not documented (U). |
| Cost and licence | Government; no figure (U). |
| Limitations | One official claim of success; no independent test, false-alarm rate or uptime. A fence is site-specific and does not generalise to a research platform. |
| Evidence | R (S4). |

### 3.6 GEC Idukki and the Mankulam AI surveillance system

| Field | Finding |
| --- | --- |
| Objective | Warn forest staff and nearby communities when dangerous wildlife approaches (S5, S7). |
| Owner and developers | KFD Mankulam division; Electronics and Communication Engineering department, Government Engineering College Idukki, led by Dr S. Santhosh Kumar; UNDP/GEF funding (S5, S7). |
| Status | Pilot from 2022; ten spots identified (S5). A separate butterfly identification app was piloted for a faunal survey in 2023 (S6). |
| Users and access | KFD and local communities; Telegram group alerts (S7). |
| Documented features | Infrared camera; detection of elephant, gaur, tiger, leopard and wild boar; picture alerts; solar power; LED boards and alarm bells planned (S5, S7). |
| Technology | Camera, microcomputer, Telegram, solar. Sources disagree: one says it works without internet (S5); another describes a SIM-based WiFi router and Telegram (S7). |
| AI models and data | CNN species detection; dataset and accuracy unpublished (U). |
| Camera and edge | Yes, on-site (R). |
| Hosting, APIs, exports | Not documented (U). |
| Cost and licence | About Rs 35,000 initial cost (R, S5). |
| Limitations | Scale, uptime and false alarms unpublished. The internet claim conflicts across sources. The butterfly app is a survey tool, not a camera-trap analytics platform. |
| Evidence | R (S5, S6, S7). |

### 3.7 Vadasserikkara joint action plan

| Field | Finding |
| --- | --- |
| Objective | Respond to recurring elephant incursions with technology and multi-department coordination (S8). |
| Owner and developers | Kerala Government: Forest, police and fire and rescue services; volunteers; panchayat (S8). |
| Status | Announced 21 November 2026; implementation not evaluated (S8). |
| Users and access | Agencies and volunteers; internal. |
| Documented features | Two AI cameras with sensor alerts; seismic sensors to 1 km; thermal drone; 8 km five-line solar fence; special task force; volunteer night watchers (S8). |
| Technology | AI cameras, seismic sensors, drone, solar fence (R). |
| AI models and data | Not documented (U). |
| Camera and edge | AI cameras reported; analytics location not specified (U). |
| Hosting, APIs, exports | Not documented (U). |
| Cost and licence | Government; no figure (U). |
| Limitations | A plan, not a result. Seismic sensing for elephants is asserted without published performance. |
| Evidence | R (S8). |

### 3.8 ANIDERS

| Field | Finding |
| --- | --- |
| Objective | Detect an animal intrusion and repel it with sound and light while alerting officials (S29, S30). |
| Owner and developers | A vendor product; the official answer records use for human-elephant conflict and a Kerala trial, without naming the vendor (S29). |
| Status | Trialled in Kerala (R); national deployments claimed (S30). |
| Users and access | Farmers and officials; device-level. |
| Documented features | PIR sensing; sound and light repellence; solar; GSM; vendor dashboard and API (S30). |
| Technology | PIR, GSM, solar, dashboard (vendor). |
| AI models and data | Detection is sensor-based; species-specific performance is not documented (U). |
| Camera and edge | Some models use cameras; edge detection claimed (R). |
| Hosting, APIs, exports | Vendor dashboard and API (R). |
| Cost and licence | Commercial; price not public (U). |
| Limitations | Vendor claims of 86–90 percent repellence from WWF trials are not independently verified. Kerala scope is unclear. |
| Evidence | R (S29, S30). |

### 3.9 REACH (KFD Research Application Management System)

| Field | Finding |
| --- | --- |
| Objective | Replace paper research permits with a tracked digital workflow (S16). |
| Owner and developers | Kerala Forest Department; Leopard Tech Labs (S16, S17). |
| Status | Live at research.forest.kerala.gov.in (V). |
| Users and access | Researchers and institutions; reviewing officers from section office to Chief Wildlife Warden; OTP-secured accounts (S16). |
| Documented features | Online application; secure document upload; live status; reviewer queries; renewals and modifications; digital permission; research repository for outcomes; officer remarks and reports (S16). |
| Workflow | Create account → submit proposal → track review → receive permission (S16). Underlying rules require institutional sponsorship and a Rs 5,000 deposit (S38). |
| Technology | Web; stack not published (U). |
| AI models and data | None. |
| Camera and edge | None. |
| Hosting, APIs, exports | Government hosting; no API documented (U). |
| Cost and licence | Government. |
| Limitations | It manages permission, not data. There is no camera-trap upload, no analytics, and no evidence that the research repository accepts datasets. |
| Evidence | V (S16), R (S17, S38). |

### 3.10 BIOMIS and E-PBR

| Field | Finding |
| --- | --- |
| Objective | A national, web-enabled repository for biodiversity information and electronic People's Biodiversity Registers (S18, S19). |
| Owner and developers | National Biodiversity Authority with State Biodiversity Boards; designed, developed and hosted by NIC (S18). |
| Status | Live. Kerala is digitising PBRs into BIOMIS; 100 registers in the first tranche (S20). |
| Users and access | BMCs, citizens, researchers; public access and login for contributors (S18). |
| Documented features | Species pages; citizen observations; e-PBR; state-wise species; PBR workflows (S18). |
| Technology | Web; NIC-hosted (S18). |
| AI models and data | None documented. |
| Camera and edge | Phone or uploaded images, not camera traps. |
| Hosting, APIs, exports | NIC; export not verified (U). |
| Cost and licence | Government and open access; the KSBB site itself is CC BY-NC-ND 4.0 (S19). |
| Limitations | PBR scope, not survey effort. Record quality varies. In 2022, 72 BMCs had recorded 2,938 species, 33 landscapes and 103 wetlands (S20). |
| Evidence | V (S18, S19), R (S20, S40). |

### 3.11 Kerala GeoPortal, Forest GeoPortal and GRMS-RIDS-GIS

| Field | Finding |
| --- | --- |
| Objective | Share state spatial data and handle forest grievances (S21, S22). |
| Owner and developers | Kerala State Spatial Data Infrastructure under the Kerala State IT Mission; Forest Department for GRMS (S21, S22). |
| Status | Live, but the direct fetch timed out during this review; the Forest GeoPortal is listed as a state portal (S21). |
| Users and access | Government departments; sign-up requires an official gov.in, kerala.gov.in or nic.in email (S21). |
| Documented features | GIS layers and a data directory; Forest GeoPortal; grievance redressal with escalation for cutting and transit permission (S21, S22). |
| Technology | Web GIS (R). |
| AI, camera, hosting, APIs | Not documented (U). |
| Cost and licence | Government. |
| Limitations | Access is restricted; forest layers were not audited; GRMS is not wildlife-specific. |
| Evidence | R/V (S21, S22). |

### 3.12 M-STrIPES (national, used in Kerala)

| Field | Finding |
| --- | --- |
| Objective | Record patrols, signs, prey, habitat and conflict so managers can plan protection (S23, S24). |
| Owner and developers | National Tiger Conservation Authority with the Wildlife Institute of India; launched 2010 (S24). |
| Status | National system; used by Kerala field staff (S1). |
| Users and access | Forest guards and managers; internal. |
| Documented features | GPS patrol tracks; sign survey; line transect; vegetation; human disturbance; human-wildlife conflict records; central GIS analysis (S23, S24). |
| Technology | Android app plus central analytical engine; GPS, GPRS, GIS (S23). |
| AI models and data | None; analysts quoted in 2017 stress it is a data-recording device, not a population estimator (S23). |
| Camera and edge | No camera-trap image analytics documented (U). |
| Hosting, APIs, exports | National; no public API verified (U). |
| Cost and licence | Government. |
| Limitations | Patrol effort is not camera-trap effort. It cannot answer the research questions BioTrack targets. |
| Evidence | V/R (S23, S24). |

### 3.13 Academic and student prototypes

| Project | What it does | Status | Evidence |
| --- | --- | --- | --- |
| Rajagiri patented AI camera trap | CNN reads ear notches, stripes and coat patterns on the trap; wireless transfer within 20–30 m; trained on KFD elephant and bear data | Patented; not deployed at scale; no accuracy published | R (S25) |
| KAU elephant alert system | Sensors and cameras send wireless messages to a control room within 5 km; under Rs 15,000; tested at Pudur and Perumbavoor | Prototype; not scaled | R (S26) |
| Saintgits IoT Wild Watch Alert | Motion sensor and webcam; YOLOv5 and SSD; LED, buzzer and mobile alerts | Controlled tests; about 3 percent false positives claimed | R (S27) |
| IIIT Kottayam intrusion detector | Mask R-CNN detection; Raspberry Pi; ultrasonic repellent; React Native alerts | Student repository; no field data | R (S28) |

None of these is a platform. They show local capability in edge detection, not in survey analytics or multi-user access.

### 3.14 Adjacent state services

| Service | Purpose | Why it matters to BioTrack | Evidence |
| --- | --- | --- | --- |
| SARPA | Snake rescue reporting, identification, first aid and hospital location; 3,600 volunteers; 77,474 rescues since 2021 | Proves Kerala can run a public reporting app at scale; a model for onboarding and volunteer dispatch | V/R (S31, S32) |
| Varudai | Tamil Nadu survey app used in the 2026 Nilgiri Tahr survey with Kerala | Shows real-time field survey data is feasible, but it is not a Kerala product | R (S33) |
| TIMBER, property marks, plantation, NTFP-IMS | Forest governance and permits | Shows the department's digital workflow style and Leopard Tech Labs' role | V/R (S39, S17) |
| India Biodiversity Portal | Public observations, maps, checklists and downloads | A source for names, vernacular and occurrence context; not camera-trap effort | V/R (S34) |

### 3.15 What could not be profiled

- **GEC Idukki has no independent project page** for the surveillance system. The evidence is KFD reporting (S5, S6, S7).
- **ONAG has no public portal** that could be verified. It appears in official and policy summaries as a wildlife-death dashboard (S1, S35), while the visible mortality portal is SHIKRA (S14). They may be the same function under two names; that is unresolved.
- **No standalone "Human–Wildlife Conflict GIS-MIS" product was found.** GIS and management-information functions appear inside WildWatch, HAWK and GRMS-RIDS-GIS (S9, S11, S22). A dedicated system may exist internally; it is not publicly documented.
- **The Kerala Forest GeoPortal could not be opened.** It is listed under KSDI, whose department sign-up uses a government email; the portal itself could not be reached (S21).

## 4. Early warning: from detection to field response

![Eleven-stage early-warning workflow assembled from documented Kerala systems](assets/phase-4-kerala/workflow.svg)

The diagram is illustrative. One system does not perform every step; the [workflow data](assets/phase-4-kerala/workflow-steps.csv) records the evidence and failure mode for each stage.

| Stage | What happens | Kerala examples | Evidence | Typical failure |
| --- | --- | --- | --- | --- |
| 1 Trigger | A sensor fires and the camera captures | All traps | V/U | Foliage, rain and heat create blanks |
| 2 Edge analytics | On-device model classifies animal, person, vehicle or blank | Mankulam, Pulpally, ANIDERS, Mission RTM | R | No edge model means every frame travels |
| 3 Transport | LoRaWAN, cellular, WiFi, Telegram or SMS carries the event | Mission RTM, Mankulam, Pulpally | R | No signal, power loss or SIM failure |
| 4 Ingest | A platform logs the detection or incident | WildWatch, Mission RTM | R | Duplicates, unknown source |
| 5 Risk | Species, distance, time, group size and local rules set priority | WildWatch questionnaire; 100 m at Pulpally; 1 km at Vadasserikkara | R | Over-alert or under-alert |
| 6 Verify | An officer or FDEOC confirms before response | WildWatch, multi-level | R | Reviewer delay, false alarm |
| 7 Alert | App, SMS, call, Telegram, LED board or bell reaches people | WildWatch, call centre, Mankulam, Pulpally | R | Alert unseen, language mismatch |
| 8 Dispatch | DFEOC, RRT, range or task force moves | Call centre, Vadasserikkara | R | Unavailability, jurisdiction confusion |
| 9 Resolve | Assign, escalate and close | WildWatch ongoing-to-completed; SMS tracking | R | No acknowledgement, silent failure |
| 10 Record | Case, mortality or patrol record created | HAWK, SHIKRA, WAMAF, M-STrIPES | V/R | Correction not propagated |
| 11 Learn | Thresholds and models updated from outcomes | Not documented | U | No feedback loop |

### Channels and recipients

| Channel | Where documented | Strength | Limit |
| --- | --- | --- | --- |
| Mobile app push | WildWatch (S9) | Rich report and status | Smartphone and data required |
| SMS | Call centre, WildWatch fallback (S9, S10) | Works on basic phones | Short, no image |
| Telephone | 1800-425-4733 (S10) | Reaches anyone | Operator load, no picture |
| Telegram | Mankulam (S7) | Fast picture alert to a group | Group membership, no acknowledgement |
| Local alarm or LED board | Mankulam, Pulpally (S4, S7) | Immediate, no handset | No record, no routing |
| Vendor dashboard | ANIDERS (S30) | Device fleet view | Commercial lock-in |

### Human verification, escalation and closure

WildWatch is the clearest documented workflow: a report triggers a threat questionnaire, high-priority incidents are verified at multiple levels, duplicates are cross-checked, and status moves from ongoing to completed (S9). The call centre adds an SMS ticket so the caller can track action (S10). HAWK adds a formal case record with e-signature and court filing (S11). **No source documents a shared acknowledgement between a camera alert and an RRT shift handover.** That seam is the most likely place for a real incident to be lost.

### Offline and connectivity

- Mission RTM explicitly chooses LoRaWAN to work where cellular coverage is poor (S3).
- Mankulam reports solar power and, in one account, operation without internet (S5); another account describes SIM WiFi and Telegram (S7). The contradiction matters: a Telegram alert cannot travel without a network.
- The call centre and SMS fallback keep a human channel open when apps fail (S9, S10).
- No source reports a measured uptime during monsoon.

### False alarms, latency and reliability

**No independent false-alarm, latency or reliability measurement was found for any Kerala system.** The numbers in circulation are claims:

| Claim | Source | Status |
| --- | --- | --- |
| Alerts in 30–60 seconds | Mankulam feature (S7) | Reported, not measured |
| Detection within 100 m | Pulpally fence (S4) | Official claim |
| Seismic detection to 1 km | Vadasserikkara plan (S8) | Announced, untested publicly |
| Alerts within 5 km | KAU prototype (S26) | Prototype claim |
| Wireless transfer at 20–30 m | Rajagiri patent (S25) | Prototype claim |
| 86–90 percent repellence | ANIDERS vendor deck (S30) | Vendor claim |
| 5,011 alerts, 2,500 crossings | Tamil Nadu rail system (S41) | Official claim, different state |

Treat these as hypotheses to test, not benchmarks. A credible trial needs a denominator: opportunities, alerts, confirmed events, false alerts, time to decision and time to arrival.

## 5. Research and biodiversity platforms

![Documented feature coverage for research and biodiversity platforms](assets/phase-4-kerala/coverage.svg)

The chart counts only documented capabilities. A short bar means the feature is not published, not that it is absent.

| Platform | Media import | AI species | Effort or RAI | Dashboards | GIS | Encyclopedia | Public access | Sensitive data |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| REACH | N | N | N | P | N | N | N | P |
| BIOMIS and E-PBR | P | N | N | P | Y | Y | Y | P |
| HAWK | N | N | N | Y | Y | P | N | Y |
| M-STrIPES | N | N | P (patrol) | Y | Y | N | N | P |
| Kerala GeoPortal | N | N | N | P | Y | N | P | P |
| WildWatch | P | N | N | P | Y | N | Y (report) | P |
| India Biodiversity Portal | P | N | N | P | Y | Y | Y | P |

### What researchers in Kerala actually use

- **M-STrIPES** for patrol, sign and conflict records. It is a recording device; analysts quoted in 2017 warn it is not a population estimator (S23).
- **Camera traps** for occupancy and abundance work, processed manually or with external tools. No Kerala platform for this was found.
- **BIOMIS and PBRs** for local species and traditional knowledge (S18, S20).
- **India Biodiversity Portal** for opportunistic observations and checklists (S34).
- **REACH** for permission, not analysis (S16).

### Metrics the literature uses, and what is missing

Standard camera-trap metrics are relative abundance index (independent encounters × 100 / active trap nights), encounter rate, occupancy with detection probability, species richness, diversity and activity patterns. M-STrIPES supplies patrol effort, not trap nights. No Kerala system was found that stores trap nights, downtime, encounter interval and detections together, which is the minimum for an honest RAI. That is the analytical gap BioTrack should fill.

## 6. Comparative analysis

### 6.1 Early-warning comparison

| System | Real-time | Edge | Auto alert | Risk rules | Human verify | Ack/resolve | Offline | Audit |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| WildWatch | Y | N | Y | Y | Y | Y | P | P |
| Forest Call Centre | Y | N | N | N | Y | P | Y | P |
| Mission RTM | Y | Y | Y | ? | ? | ? | P | ? |
| Pulpally fence | Y | Y | Y | P | ? | ? | P | ? |
| Mankulam | Y | Y | Y | P | P | N | P | N |
| Vadasserikkara | Y | Y | Y | P | ? | ? | ? | ? |
| ANIDERS | Y | Y | Y | N | N | N | Y | P |
| HAWK and SHIKRA | N | N | N | N | Y | Y | N | Y |
| M-STrIPES | P | N | N | N | Y | P | P | Y |

Y = documented, P = partial, N = not documented, ? = unknown. Full matrix with source IDs: [early-warning-matrix.csv](assets/phase-4-kerala/early-warning-matrix.csv).

### 6.2 BioTrack recommendations

Thirty capabilities were assessed: **12 Build, 7 Integrate, 1 Adopt, 5 Defer, 5 Avoid.** Original research recommendations (preserved for reproduction, not current permission policy): [biotrack-matrix.csv](assets/phase-4-kerala/biotrack-matrix.csv).

| Capability | Recommendation | Why |
| --- | --- | --- |
| Camera-trap bulk import | Build | No Kerala platform ingests survey archives |
| Blank and vehicle filtering | Build | Edge prototypes exist; no reviewable pipeline |
| Regional species ID with unknown | Build | No documented label set or unknown handling |
| Track and count in a burst | Build | Alerts are presence-based, not counts |
| Effort-aware RAI and occupancy | Build | The core analytical gap |
| Ecological dashboards | Build | HAWK dashboards are enforcement |
| GIS layers | Integrate | KSDI and Forest GeoPortal already hold state layers |
| Species encyclopedia | Integrate | BIOMIS and IBP hold names and vernacular |
| Researcher approval | Integrate | REACH already owns it |
| Incident alert and closure | Integrate | WildWatch already owns it |
| Offence and mortality records | Integrate | HAWK, SHIKRA and WAMAF are statutory |
| Sensitive location protection | Build | Enforcement concern, no productised masking |
| Predictive corridors, re-ID, population estimation, drones, bioacoustics | Defer | No validated Kerala evidence |
| A second incident app, a parallel offence register, public coordinates, alerts from research imports, a uniqueness claim | Avoid | Duplication or harm |

### 6.3 The three access levels

The owner accepted these access-level decisions. The reconciled [CORE.md](../../CORE.md#users-access-and-deployment) defines the actual requirements. Researcher permit references can be linked to REACH when available, but BioTrack's local approval must work independently. Permissions remain project-scoped and sensitive-location restrictions still apply.

| Capability | Forest administrator | Approved researcher | Student or public |
| --- | --- | --- | --- |
| Raw media and precise coordinates | Full, logged | Project-scoped, masked for sensitive species | No |
| Species encyclopedia and vernacular names | Full | Full | Full |
| Aggregated maps and trends | Full | Project-scoped | Aggregated and coarsened |
| Camera-trap analytics | Full | Full for approved project | Curated teaching sets only |
| Historical import, processing, review and correction | All authorized projects | Own approved project records and imports; archive-only | No |
| Alerts and incidents | Dispatch and close | Read approved, redacted own-project context only; no operational controls | No |
| Exports | Full, with audit | Under agreement, masked | Public aggregate only |
| User approval | Approve researchers locally | Request access locally, optional REACH permit reference | Self-register, limited; anonymous published browsing remains available |

**Why three tiers.** REACH already separates applicant from reviewer (S16). BIOMIS is public (S18). HAWK is staff-only and CERT-In certified (S11). No system combines the three over camera-trap data, so the tiering is a genuine design choice, not a copy.

### 6.4 Is the need genuine?

- **Early warning: no.** WildWatch, the call centre, Mission RTM, Mankulam, Pulpally, Vadasserikkara and ANIDERS already occupy the space. BioTrack adds value only by linking a research record to response, and that link is a hypothesis.
- **Research analytics: yes, on current evidence.** No Kerala system was found that combines camera-trap media, effort, species review, RAI or occupancy, dashboards and exports. M-STrIPES is patrol data; HAWK is offences; BIOMIS is PBR records; REACH is permits. This is the strongest unmet need in the study.
- **Tiered access and sensitive-location protection: yes, under-served.** The components exist separately; the combination does not.
- **Do not claim uniqueness from silence.** A system may exist internally without public documentation. State the finding as "no publicly documented Kerala system found", and ask KFD to confirm.

## 7. Recommendations

1. **Integrate before building.** Connect to WildWatch and the call centre for incident hand-off, HAWK and SHIKRA for offence and mortality records, REACH for permits, and KSDI for base layers. Do not create a second incident app or a private offence register.
2. **Build the analytics core.** Bulk import, blank filtering, burst tracking and counting, regional species identification with an unknown class, effort-aware RAI and occupancy, review history, and standard exports.
3. **Build the three-tier access model.** Administrator, approved researcher, student or public, with masking by species and precision.
4. **Adopt HAWK's audit pattern.** Review history, e-signature where needed, and access logging.
5. **Defer the speculative features.** Corridors, individual re-identification, population estimation, drones and bioacoustics stay out of the first release.
6. **Test the one differentiator.** Run a supervised trial at a fringe post: does one camera-trap record serve both a verified research encounter and a timely warning without double counting? That is the only claim worth defending.

## 8. Integration and reuse opportunities

| System | Reuse | Mechanism | Prerequisite | Risk |
| --- | --- | --- | --- | --- |
| WildWatch | Incident creation, verification, closure | Link or API | Written access and schema | No public API verified |
| Forest Call Centre | Ticket and SMS tracking | Reference number exchange | Agreement with KFD | Duplicate tickets |
| HAWK | Offence record hand-off | Deep link or API | Role and data-sharing terms | Confidential case data |
| SHIKRA and WAMAF | Mortality record hand-off | Reference only | Agreement | Overlap with ONAG |
| REACH | Researcher approval and permits | Link or SSO | Identity mapping | Two account systems |
| BIOMIS and IBP | Names, vernacular, checklists | Import or lookup | Licence and attribution | Taxonomic drift |
| KSDI and Forest GeoPortal | Base maps and layers | OGC services | Government access | Sensitive layers |
| M-STrIPES | Patrol effort context | Manual export or reference | Agreement | Effort definitions differ |
| India Biodiversity Portal | Occurrence context | GBIF or download | Licence | Opportunistic bias |

## 9. Remaining research and validation

| Question | Why it matters | How to close it |
| --- | --- | --- |
| Does WildWatch expose an API or only a UI? | Decides integration cost | Request technical documentation under a memorandum |
| What are the actual false-alarm and latency rates? | The core reliability claim | Supervised trial with denominators |
| Does Mission RTM store events centrally, and can research read them? | Could be a live detection source | Vendor and department briefing |
| Is ONAG the same as SHIKRA? | Avoid duplicate reporting | KFD clarification |
| Does the Forest GeoPortal expose OGC services? | Base-layer reuse | Government account and service list |
| Can research data be stored under DPDP and WPA rules? | Legal basis for the platform | Phase 13 review plus KFD data-sharing terms |
| What does a camera-trap night cost in Kerala? | Effort and procurement | Vendor quotes and field trial |
| Which species does Mission RTM's model detect? | Coverage claim | Model card or test |

These questions should be added to [STATUS.md](STATUS.md) as a cross-cutting gap: **G10 — Kerala system integration access and measured reliability.**

## 10. Evidence limitations

- **Desk review only.** No system was logged into, no API was called, no memorandum was read, and no officer or responder was interviewed.
- **News-heavy for local deployments.** Mankulam, Pulpally and Vadasserikkara rest on credible reporting, not on project documentation. Counts and dates conflict.
- **Two sources conflict on Mankulam connectivity** (S5 versus S7). The study preserves the conflict rather than choosing.
- **ONAG and SHIKRA may overlap.** The study does not assert that they are the same.
- **No performance figures.** Every latency, range and accuracy number is a claim. None has a denominator or an independent test.
- **GitHub API queries returned zero results** for four Kerala and camera-trap queries, while web search surfaced repositories. Treat the GitHub result as a tool limitation, not a census.
- **No legal advice.** Data-sharing, DPDP and Wildlife Protection Act questions need the Phase 13 review and departmental counsel.

## 11. Decision restated

Integrate with Kerala's early-warning and records systems; build the missing research-analytics and access layer; defer speculative features; avoid duplication and uniqueness claims. The evidence that would overturn this decision is a Kerala system that already ingests camera-trap archives, computes effort-aware metrics and offers tiered access, or a departmental statement that WildWatch or Mission RTM will expose research-grade data and an API. Until then, the research gap stands, and the field trial in recommendation 6 is the next real test.

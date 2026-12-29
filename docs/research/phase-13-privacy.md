# Phase 13 · Privacy, security, ethics and law for BioTrack

[Legal evidence and applicability](phase-13-law.md) · [Field and incident procedures](phase-13-protocol.md) · [Approval register](assets/phase-13/approvals.csv) · [Sources](assets/phase-13/sources.csv)

**Decision** — Start with synthetic records and disabled delivery. Before a real Kerala installation, document who can authorize the site, why capturing people is necessary or avoidable, who controls each processing purpose, what leaves the device and how records expire. A deployment that cannot answer those questions should remain a simulation.

This is a desk study against [CORE.md](../../CORE.md). It proposes safeguards for a pilot. It provides no legal clearance, field results or assurance that a system has passed security testing.

## 1. The same image can create four separate risks

Imagine an elephant near a forest-fringe path at dusk. A child appears at the edge of one frame. The original contains GPS and time. The alert service knows which staff member is on duty. The next morning a researcher wants the sequence for a paper.

|Decision|What BioTrack needs|What stays restricted|
|---|---|---|
|Check an animal hazard|Time quality, approximate approved zone, possible species, uncertainty and source reference|The child's image, identity, route, home and unrelated activity|
|Route a response|Current authorized duty contact, incident revision, expiry and acknowledgement|Personal phone list, off-duty staff and links reusable after the shift|
|Estimate survey activity|Approved animal evidence, effort, deployment alias and capture time at required resolution|Identity crosswalk, exact station and mixed original outside controlled review|
|Publish a finding|A vetted summary with enough effort context to interpret it|Exact route, recent sighting, faces, plates, identifying landmarks and hidden metadata|

The privacy question is whether an individual can be identified from the record or linked context. A blurred face may leave a distinctive uniform, motorcycle, recurring route and timestamp. Ecological sensitivity has a different test. Even a record containing no people can expose a nest, den, corridor or monitoring gap. Keep these two assessments independent. A third assessment covers copyright, access terms and permission to train or redistribute.

## 2. Proposed information flow

```mermaid
flowchart TD
    A["Approved site and minimized field of view"] --> B["Restricted capture journal"]
    B --> C{"Person possible or review incomplete?"}
    C -->|Yes or unknown| D["Isolated review and retention decision"]
    C -->|No indication| E["Candidate animal evidence"]
    D -->|Cleared derivative only| E
    D -->|No justified reuse| F["Restricted hold or verified disposal"]
    E --> G["Survey review and effort accounting"]
    G --> H["Spatial and linkage disclosure review"]
    H -->|Approved snapshot| I["Research export or public aggregate"]
    B -->|Authorized live source only| J["Minimal hazard metadata"]
    J --> K{"Fresh, authorized and reviewed?"}
    K -->|Yes| L["Restricted duty workflow"]
    K -->|Uncertain| M["Duty review or approved fallback"]
    K -->|Expired| N["History only"]
```

*Figure 1. Two independent paths for a mixed encounter. A possible hazard can reach authorized review as minimal metadata while imagery remains isolated. A historical import has no route to live dispatch. These are proposed boundaries, not a deployed system.*

**Minimize at source.** Compare alternative camera positions, narrower fields of view and masking before committing to collection. Avoid homes, bathing areas, schools, routine gathering spaces and sensitive cultural sites. Disable audio and unrelated telemetry. Check placement after vegetation changes or a moved mount. If a legacy SD camera cannot filter locally, treat the entire card as restricted until controlled intake. Account for both card loss and human access during transport.

**Handle uncertainty conservatively.** Inspect whole sequences, including IR, low light, reflections, partially visible people and people behind animals. Animal and human labels can coexist. A low person score or a blank prediction cannot clear a release. Review a sample of negatives across day, IR, rain and device types. Keep a restricted measure of missed human appearances. Stop the affected release route when an identifiable person escapes screening. Do not infer identity, age, occupation, caste, community membership, intent or criminality from appearance.

**Preserve research integrity.** Mark withheld frames as unavailable for the relevant analysis. Do not convert them into empty triggers or silently drop active nights. Estimate how exclusions differ between forest interiors, fringe paths and time bands before comparing activity. A redacted derivative that obscures a second animal needs a count-quality flag. Use the [Phase 7 effort contract](phase-7-protocol.md). Privacy corrections can require reissuing a report while keeping a minimal revision history.

## 3. Kerala field ethics

[Conservation monitoring principles](https://doi.org/10.1111/csp2.374) emphasize necessity, proportionality, engagement, transparency, rights and data protection. These are ethical guidance. [Forest Rights Act section 5](https://faolex.fao.org/docs/pdf/ind77867.pdf) also makes local forest governance material to site selection. Determine the affected rights holders, Gram Sabha and other competent bodies with the field partner.

- **Before installation**, discuss the intended wildlife question with people who use the area, including forest-dependent households, women, seasonal workers, guides and staff. Provide separate opportunities for people who cannot safely disagree in a public meeting. Record concerns without attaching them to wildlife observations. Consider relocation, shorter sampling or no camera.
- **Explain the actual practice** in Malayalam and locally appropriate languages, using oral explanation and accessible formats where needed. Describe collection, review, authorized sharing, disposal, limits of warning coverage and a reachable complaint channel. Avoid publishing precise equipment locations. Community agreement and signage cannot substitute for a required legal ground.
- **During deployment**, monitor complaints, avoidance of essential routes, repeated bycatch, wildlife disturbance, differential service during outages and disproportionate attention to particular settlements. Give the field lead authority to suspend capture. Never require a person to approach a camera or animal to exercise a complaint.
- **At closure**, retrieve devices and cards, check for abandoned equipment, report outcomes back in understandable terms and explain remaining retention or unresolved issues. Seek renewed review before repurposing survey infrastructure for enforcement, employee monitoring or commercial training.

Suggested notice for local review, with placeholders requiring completion before use

> [Responsible institution] is studying wildlife in this area until [date]. Cameras may also record people. [Explain how images are restricted, shared and retained.] For questions, objections or help, contact [local office and accessible channel]. This study does not guarantee an emergency warning. Use [approved emergency route] for immediate danger.

A person at a restricted location may be a resident exercising rights, a worker or someone needing assistance. The interface should say “Person visible · context unknown”. Exclude face search, cross-camera person tracking, watchlists and automatic allegations from this pilot. A serious safety concern goes through a separately authorized human process.

## 4. Protect sensitive wildlife and community locations

Follow [GBIF sensitive occurrence guidance](https://docs.gbif.org/sensitive-species-best-practices/master/en/) and the [Phase 8 spatial protocol](phase-8-protocol.md). Assess sensitivity by species, season, site, current threat, community context and intended audience. A single rounding distance cannot protect every record. A large cell intersecting one known watering point can still identify the site.

|Audience|Suggested view|Reason to withhold|
|---|---|---|
|Field team|Exact station only for the current authorized task|Shared device, former shift, compromised account or obsolete deployment|
|Survey analyst|Stable alias and required habitat or spatial precision under agreement|Coordinates unnecessary for the stated question|
|Research partner|Reviewed subset with purpose, expiry and restrictions on onward sharing|Unclear rights, linkage to other datasets or unreviewed overseas processing|
|Public dashboard|Frozen, delayed summaries with generalized area, effort and documented uncertainty|Rare combinations, recent conflict routes, protected habitats or repeated-query reconstruction|

**A synthetic disclosure test.** A dashboard reports 21 sightings for an area. A second download reports 20 for the same period excluding a protected group. Subtracting reveals one sighting despite suppression of the protected row. [Example data](assets/phase-13/release.csv). Review related totals and previous releases together. Withhold a complementary cell, merge categories or coarsen the time window. Test this across maps, spreadsheets and API filters. No minimum cell count guarantees anonymity.

Generate public outputs server-side from an approved snapshot. Remove EXIF, filenames, free-text directions, exact timestamps, stable station crosswalks and geographic clues in thumbnails. Inspect tiles, tooltips, vector features, embedded spreadsheet sheets, report metadata and cached links. Record generalization, uncertainty and exclusions. If mandatory scientific exchange fields cannot safely be supplied, issue a labelled aggregate or withhold the release.

## 5. Security decisions that change the design

The [Phase 11 architecture](phase-11-architecture.md) separates survey processing from duty dispatch. Extend it with restricted originals, a separate location crosswalk and a disclosure-reviewed export store. An anonymous public viewer should have no route to the raw store. [CORE.md](../../CORE.md#users-access-and-deployment) now requires role-based access and Forest Department researcher approval in the first release. Named privileged and researcher accounts, scoped access, approval and revocation are required; public access includes anonymous cleared publications and limited self-registered accounts. Researchers may import and correct approved project archives and see only explicitly cleared redacted historical incident context; no dispatch or live operation. Researcher approval alone does not authorize sensitive coordinates or identifiable footage. The existing pilot safeguards and permissions remain required.

|Failure|Proposed protection|Evidence to collect|
|---|---|---|
|Card or gateway lost|Minimize stored data, use supported storage encryption, separate device credentials and short offline authorization. Where encryption is unavailable, reduce exposure or change device.|Inventory, last sync, residual offline data and witnessed revocation|
|Staff or partner accesses another project|Enforce project, purpose and object checks on each request. Use MFA for privileged access and separate time-limited approval for precise exports.|Denied cross-project reads and periodic access review|
|Untrusted upload or misleading EXIF|Stage privately, check content and resource limits, isolate decoding and validate deployment and time before acceptance.|Quarantine disposition and correction provenance|
|Retried or stale hazard|Bind authenticated source, stable ID, expiry, current zone and approved recipient revision. Recheck on send.|No historical sends in replay, duplicate suppression and explicit unknown outcomes|
|Provider or shared phone exposes a sighting|Prefer a short opaque reference and approved zone alias. Keep precise detail inside authenticated access. Review lock-screen previews, forwarding, backups and group membership.|Provider flow inventory and end-of-shift access test|
|Logs or model artifacts leak data|Allowlist telemetry fields, segregate audit access, exclude media from public CI and trace training inputs through derived models.|Redacted logs and a versioned training manifest|
|Backup restores deleted data|Protect backup keys separately. Restore in isolation, reconcile deletion and hold records and disable outbound delivery.|Witnessed restore with no reappearing records or repeated alerts|

Do not promise that remote revocation erases a disconnected device, that a forwarded SMS can be recalled or that deleting a training file removes its influence from a model. These residual risks determine whether the original collection or disclosure is acceptable.

## 6. Decision for the project

Proceed with synthetic drills and a private approvals register. A real field trial needs current site permissions, an agreed purpose and data schedule, accountable operators, community review, tested containment and recovery, and an authorized response procedure. A public release requires a separate disclosure decision. See the [legal review](phase-13-law.md) for the phased DPDP timeline, Kerala disaster context and limits of the research exception. The [operating protocol](phase-13-protocol.md) assigns the next actions and stop conditions.

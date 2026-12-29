# Phase 13 · Field safeguards and incident response

[Study](phase-13-privacy.md) · [Legal analysis](phase-13-law.md) · [Approval register](assets/phase-13/approvals.csv) · [Data inventory](assets/phase-13/inventory.csv) · [18 tabletop scenarios](assets/phase-13/drills.csv)

Proposed procedure for an institution to adapt. All approvals start pending. Keep completed records and operational contacts outside this public repository. Run synthetic exercises with external delivery disabled. No notifications were sent and no systems were tested.

## 1. Before installation

Use the [NIST Cybersecurity Framework](https://www.nist.gov/cyberframework) functions as an organizing aid. Governance assigns decisions, identification inventories exposures, protection limits access, detection surfaces anomalies, response limits harm and recovery checks what returns to service.

1. **Name accountable people.** Assign a sponsor, field lead, community liaison, privacy contact, incident commander, security point of contact, duty authority and records officer. A small team may combine functions. Require independent review for exceptional disclosures. Record substitutes for nights and weekends.
2. **Walk the site with authorization.** Review the actual view in daylight and IR with consenting test staff. Check reflections, seasonal traffic, public paths and likely camera movement. Document rejected alternatives and the least intrusive workable placement. If people cannot reasonably be excluded, obtain the processing decision before the first real capture.
3. **Complete a privacy and conservation impact review.** For each purpose record affected groups, harm, likelihood and severity, less intrusive alternatives, legal basis, owner, controls, residual risk, approver and next review. Include potential harassment, physical harm from false warnings and exploitation of location data. Reopen on relocation, changed purpose, new vendor, model change or complaint.
4. **Fill the inventory privately.** Extend each row with authoritative source, replica locations, jurisdiction, lawful ground, recipients, retention floor, deletion date or trigger, hold authority and verification evidence. Mark unresolved fields explicitly. No silent indefinite retention.
5. **Test operation and recovery.** Use the [Phase 10 field protocol](phase-10-protocol.md), [Phase 11 failure cases](assets/phase-11/failure-cases.csv) and [Phase 12 usability trial](phase-12-trial.md). Use only synthetic or explicitly cleared fixtures. All official builds and automated validation belong in GitHub Actions. Keep credentials, private reports and real images out of artifacts.

## 2. Access and disposal

Use named accounts and purpose-limited access. Survey reviewers receive cleared derivatives. A small designated team handles quarantined originals. Duty users receive only current information needed for the incident. Researchers get approved snapshots, may import and correct their permitted project archives, and may see cleared redacted historical project incident context. Public accounts are limited to published material; no elevated access by self-registration. Support staff receive sanitized diagnostics. Maintain separate authority to approve a release. Revoke access on assignment changes and log any exceptional access with reason and expiry.

For requests or complaints provide an accessible offline channel alongside digital contact. Verify identity proportionately without requiring new face recognition. Use approximate time and area to narrow a search privately. Do not expose other people's presence. Record the decision, redactions, appeal route and response time. A deletion request triggers review of active law, holds and linked derivatives. Communicate what can be deleted, what must remain and why.

On approved disposal remove working copies, thumbnails, crops, exported files, object versions and device caches. Record processor confirmation. Track offline devices until they reconcile or are formally recorded as residual exposure. Restrict backups pending rotation. Replay the deletion ledger before any restore becomes visible. Trace training lineage and decide whether a checkpoint needs withdrawal, replacement or retraining. Keep a minimal disposal record without reproducing the deleted content.

## 3. Incident response with separate clocks

**Example.** A partner reports at 09:00 IST that an exported map included exact camera coordinates and an identifiable bystander. Treat the initial report as potentially starting multiple clocks. If 09:00 is the applicable CERT-In trigger, six hours ends at 15:00 IST that day. Do not wait for a complete affected-person count. The example illustrates timing only.

|Track|Trigger and action|Evidence|
|---|---|---|
|Physical safety and conservation|Immediately engage authorized responders if leaked routes, equipment or false warnings create danger. Stop the affected sharing path and preserve the established fallback.|Duty handoff, exposed asset classes and mitigation owner|
|CERT-In|For covered service providers, intermediaries, data centres, bodies corporate and government organizations, assess Annexure I immediately. The directions require reporting covered incidents within six hours of noticing or being brought to notice. Include data breaches and leaks in triage.|Initial known facts, incident time, notice time, official submission receipt and supplements|
|DPDP where in force and applicable|Under section 8(6) and Rule 7, notify each affected Data Principal and the Board without delay on awareness. Provide detailed Board information within 72 hours of awareness unless the Board permits longer on written request.|Separate awareness time, communications, protective advice, mitigation, cause, updates and evidence of any extension|
|Contracts and records|Notify the responsible institution, providers, insurers or competent authorities under applicable terms. Check independent duties of each party.|Contract clause, owner, deadline, handoff and response|

Sources include [CERT-In directions i–iv and Annexure I](https://www.cert-in.org.in/PDF/CERT-In_Directions_70B_28.04.2022.pdf), [FAQ including Q30–35](https://www.cert-in.org.in/PDF/FAQs_on_CyberSecurityDirections_May2022.pdf) and [DPDP commencement caveats](phase-13-law.md). The 72-hour interval concerns supplemental Board detail. It is not a grace period for initial notice. A wildlife-only leak still merits security and conservation triage. A delivery failure can involve urgent safety harm even without personal data exposure.

### Response checklist

- **Record and contain.** Start a restricted case with first notice, awareness, time source, affected projects and who is coordinating. Disable exposed links, revoke implicated credentials, pause compromised automation and preserve safe manual reporting. Verify the current official notification channel before use.
- **Preserve proportionately.** Preserve original evidence under controlled access, record transfers and avoid distributing additional copies. Keep the unaltered source separate from redacted working copies. Track who accessed evidence and why. Record device clock drift and receipt time. Follow applicable CERT-In clock synchronization and point-of-contact requirements.
- **Assess parallel duties.** Identify people, species, location precision, recipients, downloads, downstream processors and potential harm. Provide known facts through authorized channels within applicable deadlines and supplement later. Coordinate with providers without assuming their report discharges the project's obligations.
- **Communicate safely.** Explain what happened, likely consequences, mitigation, protective steps and an accessible contact in appropriate languages. Use an individually appropriate channel. Do not repeat a precise wildlife location or reveal other affected people. Obtain advice for incidentally captured people who cannot be contacted. Do not build a face-identification database to find them.
- **Recover.** Restore in isolation, reconcile revoked access, deleted records, backup versions, prior sends and pending approvals. Verify stale incidents cannot reissue. Obtain sign-off before reopening. Review complaints, access changes, vendor performance and whether the deployment should continue.

## 4. Exercise and stop criteria

Run each [drill](assets/phase-13/drills.csv) with fabricated identifiers and a facilitator recording start time, expected action, observed action, deadline calculation, evidence reference, owner and retest outcome. Include connected and disconnected variants. Keep completed worksheets restricted. Use the [synthetic subtraction case](assets/phase-13/release.csv) to test a pair of releases that appear harmless separately.

Count failures and delays per exercise. For screening, independently label authorized whole bursts and report missed person-bearing bursts divided by all reference person-bearing bursts, with uncertainty and counts by lighting and site class. Measure both erroneous withholding of usable wildlife evidence and missed human content. Report median and worst time to revoke access and document whether the disconnected copy remained readable. A zero in a small trial cannot establish safety.

Stop the affected operation for unapproved capture, an exposed sensitive record, an unauthorized send, a lost legal hold, an unowned reporting deadline or an unresolved community safety concern. Preserve urgent fallback channels. Resume only after accountable review, corrective action and a witnessed repeat of the failed case.

### Product scope alignment (29 December 2026)

Before any operational pilot, verify department approval, rejection, expiry and revocation of researcher access; deny cross-role operations on APIs, media, maps and exports; inspect cleared public snapshots for sensitive locations and personal information; and audit both manual and automatic warning workflows with delivery disabled or isolated consenting test recipients.

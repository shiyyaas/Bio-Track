# Phase 11 · Contracts and acceptance trial

[Architecture](phase-11-architecture.md) · [22 proposed failure cases](assets/phase-11/failure-cases.csv) · [Evidence](phase-11-methods.md)

These contracts describe a proposed design. No endpoints, deployments or live integrations exist in this study. Keep delivery disabled, use synthetic media and run external drills only with test recipients under [Phase 9](phase-9-protocol.md).

## 1. Ingress and trust

|Proposed interface|Required behaviour|
|---|---|
|POST /v1/imports|Register a manifest, project, deployment hint and stable import key. Server assigns archive origin. Reject any attempt to escalate provenance.|
|POST /v1/live-events|Authenticate enrolled device and binding to project and deployment. Accept the same stable envelope after reconnect. Return a durable receipt including disposition, even for stale evidence.|
|POST /v1/media and completion request|Authorize object scope and expected size. Issue short-lived upload access. Finalize only after checking bytes and checksum. Bind to a capture independently of the live decision.|
|POST /v1/observations/{id}/revisions|Require expected prior revision and client mutation ID. Return conflict on concurrent changes. Persist reviewer, reason and changed fields.|
|POST /v1/incidents/{id}/releases|Require current assessment, approval, allowed audience, policy version and expiry. Recheck eligibility in the transaction.|
|POST /v1/releases/{id}/acknowledgements|Bind the authenticated duty recipient and particular revision. Preserve late acknowledgements without closing a newer release.|
|GET /v1/sync?cursor=…|Return authorized changes and tombstones in committed order. A stale cursor requires a fresh authorized snapshot. Never use camera timestamps as synchronization cursors.|

**Identity.** Scope source IDs to project, device, boot session and capture sequence. Include schema version, immutable capture instant, source timezone, clock offset and error bound, deployment revision, payload digest and optional asset references. Persist the ID on the device before transmission. Issue a new boot session after resets. Keep credentials separate from media metadata. Store server receipt and processing times independently. Preserve EXIF verbatim in restricted storage and record corrections separately.

For a unique source key, identical canonical payloads return the original receipt. Conflicting payloads go to quarantine. A changed prediction creates a new inference run. A changed preview is a new asset. Media hashes can identify equal bytes but thumbnails and originals will differ. Cross-channel matches without a trustworthy source identifier need corroborating camera, time, sequence and review. Never merge by timestamp alone. A card can attach to an existing live record without gaining authority to create a new candidate.

**Offline edits.** Keep local mutation IDs, base revision and an encrypted or otherwise protected local cache. Sync immutable additions before edits. On conflict display both decisions with provenance and require explicit resolution. Assign cursors through a serialized per-project change log or a proven commit-ordered feed. A plain sequence allocated before commit can make a slower transaction invisible to a client that advanced its cursor. Expire offline access and route deletion tombstones to returning devices under the retention policy.

## 2. Durable intake and processing

```mermaid
sequenceDiagram
    participant G as Gateway journal
    participant A as Live API
    participant D as Database
    participant W as Live worker
    participant S as Dispatcher
    participant T as Test sink
    G->>A: Stable envelope
    A->>D: Commit receipt, evidence and eligible work together
    D-->>A: Committed
    A-->>G: Metadata receipt
    G->>A: Retry same key if reply lost
    A-->>G: Original disposition
    W->>D: Claim work with lease generation
    W->>D: Validate generation and store assessment
    Note over W,D: Duty approval and current policy required
    W->>D: Commit approved release and outbox together
    S->>D: Claim and recheck freshness
    S->>T: One authorized attempt
    alt Status known
        T-->>S: Provider reference
        S->>D: Record provider state
    else Outcome uncertain
        S->>D: Mark unknown and reconcile
    end
```

*Figure 2. An intake receipt proves only that the envelope was committed. Media verification, provider acceptance, handset evidence and human acknowledgement are separate facts.*

- **Local files.** Write to staging, flush, verify and finalize on the same filesystem before marking ready. Reconcile orphan files and missing references on restart. Keep local originals until the required independent copy checks pass. Test SQLite checkpoints under sustained reads and power loss.
- **Server objects.** Use opaque, immutable object identifiers per project. Separate untrusted staging from clean storage. Limit bytes, pixel counts, duration and decoder resources. Validate format and decode in isolated workers with restricted network access. Preserve original metadata privately and strip shared derivatives. On interrupted tus uploads query the accepted offset. For multipart transfers persist part identifiers, verify completion and expire abandoned parts. Database and object storage do not share an atomic transaction. Reconcile both directions and respect legal holds before cleanup.
- **Leased jobs.** In a short transaction select ready items in deadline order with a deterministic tie-break using FOR UPDATE SKIP LOCKED. Write worker, lease deadline, incremented generation and attempt number. Commit before expensive work. Renew under that generation. Accept completion only from the current unexpired owner and generation, atomically recording a unique output keyed by input revision, stage and configuration digest. Expired workers may leave staged objects for cleanup. Sweep abandoned leases, cap retries and isolate poison inputs. Use normal consistent reads for reports.
- **Isolation.** Give survey jobs and live jobs distinct capacity limits and connection budgets. Reserve dispatcher capacity. Sample oldest age, lock wait, retries, disk pressure, WAL growth and queue lag. Limit long report transactions and measure vacuum progress. If polling and churn degrade live writes, compare a broker-backed worker against the same incident and restore cases. Keep the outbox as the committed intent.
- **External side effects.** Uniqueness on release, intended recipient and channel prevents duplicate intents. Append attempts separately. Persist an attempt before calling a provider. A crash after provider acceptance leaves an ambiguous outcome. Reconcile via provider references or supported idempotency keys. If unavailable, mark unknown and involve the duty fallback before the deadline. A database transaction cannot guarantee exactly one external delivery.

## 3. Eligibility and spatial decisions

Only a live intake transaction can mint a camera-derived eligibility record. The updated [product scope](../../CORE.md#warning-initiation-and-response) also permits a separate authenticated manual duty-officer intake grounded in independently verified current evidence; it must mint its own audited eligibility record, use the same freshness, authorization and dispatch gates, and never accept archive processing as its trigger. Require a foreign key to that record for a candidate. Deny import and model workers write access to eligibility, release and outbox tables. Reprocessing can append analysis but cannot mint eligibility. A human review of historical media has no dispatch action.

For corrected capture time t, combined uncertainty u and approved useful window W, the earliest expiry is t − u + W. At intake, review, retry and dispatch require current time plus a conservative bound on remaining work to be strictly earlier than expiry. Reject unknown bounds, future-clock anomalies and invalid or superseded policy. Use the [Phase 9 gate fixtures](assets/phase-9/gates.csv) under their original assumptions and add downstream-delay cases. W requires local approval.

Use the deployment valid at capture with half-open intervals and an explicit conflict state for overlapping assignments. Check geometry validity, SRID, axis order and location uncertainty per [Phase 8](phase-8-protocol.md). ST_DWithin on geography supports metre thresholds. ST_Covers includes a polygon boundary. For a point near a boundary, compare positional uncertainty against distance to that boundary in consistent units and route ambiguous overlap to review. Check current jurisdiction and duty authority again before release. A point in a buffer proves neither travel direction nor unauthorized human activity.

Serialize incident matching for a bounded project and response scope, then re-query open incidents inside the transaction. Overlapping zones require a canonical owner or manual escalation. Do not deduplicate separate herds solely by species and time. Record evidence for merges and splits. Link changes in severity to a new assessment with explicit supersession.

## 4. Reproducible research and privacy

Freeze approved revisions, deployment validity, downtime, event grouping parameters, taxonomy, clock interpretation and disclosure policy together. A correction marks affected survey periods stale. Recompute adjacent grouping windows or the entire affected station series when chaining can propagate. Preserve a previous snapshot identifier and manifest subject to authorized retention. Report sensitivity to grouping choices. Filter maps, tables, tiles, downloads and log fields at the server. Restrict repeated differencing queries that could reveal sensitive sightings.

|Export resource|BioTrack mapping|Validation|
|---|---|---|
|Camtrap DP deployments|Stable deployment ID, interval, approved location and uncertainty|Check units, coordinates, missing values and temporal consistency. Include downtime detail in an accompanying effort file.|
|Media|Media ID, deployment ID, capture timestamp, approved access reference|Verify links, timestamp offsets and access rights. Do not embed temporary private download credentials.|
|Observations|Observation ID, deployment, media or event references, classification and count|Validate the pinned schema, observation level, blank and unknown semantics. Preserve local track IDs separately.|
|Restricted companion records|Review lineage, inference configuration, effort mask and policy versions|Keep incident routing and recipient identities outside scientific exchange. Validate a round-trip against record counts and representative corrections.|

If a public derivative cannot meet mandatory schema fields safely, withhold it or publish a separately labelled aggregate. Never manufacture coordinates to pass validation.

## 5. Recovery, operations and acceptance

1. Agree maximum tolerable data loss and recovery time separately for evidence, incident history, dispatch and derived maps. Keep encrypted database base backups plus continuous WAL archives, versioned media inventories, policies and configuration. Protect recovery keys separately. Rehearse restoring both stores to a compatible point.
2. Restore in isolation with all delivery credentials disabled. Reconcile receipts, object versions, incomplete uploads, retention deletions and provider attempts since the restore point. Rebuild derived views and compare snapshot totals. Replay field journals without renewing eligibility. Require explicit duty-owner sign-off before enabling new sends.
3. Emit opaque trace IDs, coarse site classes and stage durations. Exclude raw images, filenames, tokens, exact coordinates and recipient identifiers. Measure p50/p95 and worst latency with timeout counts, missing evidence, duplicate incidents, stale suppressions, review backlog, acknowledgement coverage and time to recovery. Count misses in the independent reference denominator.
4. Use GitHub Actions for all official builds and automated validation. Pin third-party actions, minimize token permissions, lock dependencies and retain artifact digests. Exercise migrations against the previous schema with synthetic records. Add fields first, support old clients, backfill, verify and only then retire obsolete fields. Roll back code independently of destructive data changes. Field-test the exact downloaded artifacts separately.
5. Run [all proposed cases](assets/phase-11/failure-cases.csv) with delivery disabled, then shadow a representative import and concurrent live burst. Compare the same workload with workers pooled and reserved. Repeat cold and warm, with interrupted transfers, storage pressure and slow review. Record component versions, topology, trial duration, raw counts, configuration, uncertainty and any manual intervention.

**Stop the pilot** for any archive-triggered warning, unapproved disclosure, silent data loss, overwritten review or unexplained duplicate release. Require witnessed restore, agreed live deadline performance across tested conditions and a staffed fallback. No pass rate or production readiness has been demonstrated.

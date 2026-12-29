# Phase 11 · Evidence and capacity calculations

[Architecture](phase-11-architecture.md) · [Contracts and trial](phase-11-protocol.md) · [Primary documentation](assets/phase-11/sources.csv) · [Search log](assets/phase-11/search.csv)

## Scope and method

Targeted engineering review, 29 December 2026 UTC, against repository revision eefaa25. CORE.md specifies workflows and leaves technology open. Phases 4–10 address tools, model evaluation, ecology, maps, alerts and hardware individually. The remaining decision is how to preserve their constraints across software boundaries, including a delayed import, reprocessing and crash recovery.

Three Exa MCP queries were rate limited. No Exa snippets were used as evidence. Retrieved 25 primary documentation pages directly, selecting product behaviour, standards, failure semantics and maintenance policies relevant to those decisions. The [register](assets/phase-11/sources.csv) records the URL and claim for each. This review does not rank products by popularity or infer production performance from documentation. Moving documentation may change. Record exact software versions and compatibility before deployment.

|Evidence group and register keys|What the documentation establishes|Design inference to test|
|---|---|---|
|desktop, addax, connect|Local use, bulk safeguards and camera requirements|Prefer reuse if actual exports preserve correction and incident identities.|
|wal, sync, pg, outbox, celery, fast|Single WAL writer, synchronization tradeoffs, queue locking, duplicate delivery and worker caveats|Try a local journal and database-backed central queue. Measure contention and recovery before adding a broker.|
|geo, cover, cam, tiles, leaf, django|Spatial predicate semantics, exchange tables, offline tile policy and GIS interfaces|Validate boundary uncertainty and disclosure before choosing map rendering.|
|s3, tus, mqtt, upload|Multipart lifecycle, resumable offsets, protocol specifications and upload controls|Test interrupted transfers on the actual endpoint. The MQTT index supplies protocol references only.|
|version, pitr, actions, otel|Support horizon, archive continuity, action pinning and sensitive telemetry guidance|Rehearse restore and audit artifact and log handling.|
|ort, license|Execution-provider priority and published vendor licensing options|Inspect CPU fallback and clear rights independently for each model.|

Evidence is linked with original factual summaries only. External documents, logos, sample code, weights and imagery remain under their respective terms. No redistribution rights are assumed. Both Mermaid diagrams, the failure matrix and the arithmetic are original BioTrack research materials. The diagrams are embedded in the study and protocol so GitHub can render them directly. No private locations, footage or recipient data were used.

## Illustrative model

[Capacity script](assets/phase-11/capacity.py) · [Nine calculated cases](assets/phase-11/capacity.csv) · [Phase 10 assumptions](assets/phase-10/load.csv) · [Phase 9 simulation conditions](phase-9-methods.md)

Use 10, 50 or 200 cameras and 50, 500 or 2,000 triggers per camera per day. No Kerala fleet count or local trigger frequency is inferred. Let N be the product. Use decimal storage units.

- Daily originals = N × 3 × 0.6 MB. Multiply by 30 and divide by 1,000,000 for monthly TB. Daily previews = N × 0.1 × 0.03 MB.
- Mean uplink in Mb/s = daily GB × 8,000 / 86,400. This assumes continuous transfers without overhead, retry or outages. A six-hour transfer window quadruples the necessary average while connected.
- Average arrivals λ = N / 86,400 triggers/s. Assume processing capacity μ = 2 triggers/s for the whole survey pool. Load fraction = λ / μ. A 12-hour compute outage with arrivals continuing accumulates 43,200λ triggers. Divide by μ − λ and convert to hours for recovery. At λ ≥ μ there is no finite catch-up under sustained arrivals.
- At 50 × 2,000, daily arrivals are 100,000. A 12-hour interruption leaves 50,000 queued. Net clearance is 72,800 per day, so recovery takes about 16.48 hours. To clear within six hours requires 1.1574 + 50,000 / 21,600 ≈ 3.4722 triggers/s before headroom.

To reproduce the document arithmetic from the repository root using Python 3, compare standard output to the committed table.

```sh
python3 docs/research/assets/phase-11/capacity.py | diff - docs/research/assets/phase-11/capacity.csv
```

This deterministic fluid calculation ignores burst variance, nonuniform media sizes, video decoding, GPU batching, human review time and simultaneous network recovery. It cannot provide latency percentiles or an availability guarantee. Measure per-stage arrival and service traces on authorized hardware, including blanks, IR, rainy foliage and mixed species. Replay identical traces with isolated and shared worker capacity. Report independent passage misses under the [field protocol](phase-10-protocol.md). No wildlife performance or active-night estimate was measured in Phase 11.

### Product scope alignment (29 December 2026)

The [updated access and deployment scope](../../CORE.md#users-access-and-deployment) adds three access levels and scoped researcher approvals. Existing calculations and technology comparisons do not validate authentication, authorization, disclosure controls or either warning path; these require new implementation tests.

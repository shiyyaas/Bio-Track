# Phase 9 · Evidence and reproducible timing experiment

[Study](phase-9-alerts.md) · [Field and delivery protocol](phase-9-protocol.md) · [Sources](assets/phase-9/sources.csv) · [Discovery queries](assets/phase-9/search.csv)

## Evidence trail

Targeted review on 29 December 2026 UTC. We read [CORE](../../CORE.md), the research and evidence indexes, Git history, [Phase 2](phase-2-pilot.md), [Phase 4](phase-4-competitors.md), [Phase 8](phase-8-protocol.md) and the earlier scenario data. The new question was how much time remains for human action through a real delivery chain, particularly after a delay or partial failure.

Exa returned seven results on wildlife alerts, including the JICA report. Two regulatory queries reached the free limit. We checked TRAI and provider pages directly. Three Europe PMC queries returned 112 records, 102 distinct by lowercased DOI or record ID. Titles were filtered for wildlife monitoring, communication and field evidence. Unrelated clinical surveillance and other uses of the word alert were excluded. Preprints and final publications were treated as related reports, including the Iridium and West Bengal studies. Results are targeted, with no completeness claim.

| Source ID in register | What was checked | Limit or decision |
| --- | --- | --- |
| jica | RESOLVE report, executive summary, deployment sections, p.12 response, p.15 evaluation and pp.19–20 connectivity and battery observations | Conditional selection and discretionary response. No complete delay distribution. The count of active units is a snapshot. |
| wb, tiger, peer | Indexed abstracts. Exa also surfaced the West Bengal full-text timing passage. The satellite preprint led to the final article. | Report timing from the JICA document directly. Preserve the satellite median and the tiger study's app endpoint. Do not pool means and medians. |
| ke, kod | Kerala institutional account and Kodagu article | Check operations with the local division. Telemetry on a collared animal has different coverage from a fixed camera. |
| sim | TRAI press release 26/2025, Annexure A, Kerala service area | Drive-test average upload rates cover specified routes and radio modes. No forest signal map or carrier recommendation follows. |
| 11196731, 13608189 | Australian feral-cat monitoring economics and LoRa visual sensing review | Travel and service costs matter. Source-specific savings and radio constraints cannot substitute for a local trial. |
| ni, connect | Vendor FAQ and camera documentation | Confirm firmware and integrations independently. The [pinned Phase 4 references](assets/phase-4/sources.csv) CL and RULE distinguish bulk suppression from a cooldown that begins on queueing. |
| mqtt, mqtt2, cap, rel, outbox, aws | Protocol standards and implementation guidance | Transport, business processing and human acceptance are distinct. The offline experiment does not certify compliance. |
| trai, india, sms, msg, encoding, tls, tele, telFAQ, push, sachet | Bulk messaging, route restrictions, queue lifetime, callbacks, limits and public portal | Provider behaviour and terms can change. Reconfirm account and route eligibility, including two-way capability. |
| lor, cl, radio, lor2 | Network topology, receive windows, India plan reference and regional specification listing | No Indian regulatory approval, satellite entitlement or RF range inferred. Verify current DoT/WPC conditions for the actual equipment with the responsible authority. |

The official PDFs were read outside the repository. SHA-256 for the JICA report is `a4314c21bc7909fe773999b305628f1bc06c2a9e4d047c0afa03d421d5b24a1b`. The TRAI report hash is `21dac973826dd8ee75669934ff1b488a1c7e943844507230975f1e6f1129fbb1`. Rights to photos, maps, publisher text, vendor assets and third-party code are not assumed. The repository links to originals, summarizes findings and includes original code, synthetic data, text examples and graphics only. No operational contact, media or location is included.

## Reproduction

Run from an empty scratch directory with Python 3.10 or later and assertions enabled. The [script](assets/phase-9/replay.py) uses only the standard library and has no external delivery or network calls. It calculates research examples without building BioTrack.

```sh
assets=/path/to/Bio-Track/docs/research/assets/phase-9
python3 "$assets/replay.py"
for f in scenarios.csv trace.csv gates.csv messages.csv shared.csv queue.svg shared.svg
do
  diff -u "$assets/$f" "$f"
done
```

### Queue model

- Capture times are 0, 60, …, 3540 seconds. All 60 synthetic positives are distinct and available to a single serial transmitter five seconds after capture. Outage starts at second 900 and lasts 0, 180 or 600 seconds. Timing resolution is one second, with at most one completed transfer per step. The loop ends after 3600 + deadline + 10 seconds. Unfinished work is censored as backlog.
- The two goodputs are 32 and 128 decimal kb/s, giving 4,000 and 16,000 bytes per second. Transfer payloads are 300,000, 30,000 or 500 bytes. During outage no bytes move. Interrupted uploads resume without extra cost. New jobs join the tail. No archive traffic competes.
- FIFO sends every image in order. Expiry-aware variants remove head jobs when current age plus 40 seconds reaches the deadline, including partly transferred jobs. They do not look ahead to the remaining upload size. This deliberately simple rule can still waste bandwidth. A better field candidate would reserve a conservative completion estimate and test the harm of rejecting borderline observations.
- The deadline is 120 or 300 seconds after capture. A completed transfer at age A is **useful** only when A + 40 is strictly less than the deadline. **Late** means ingestion precedes the deadline but the full 40 seconds no longer fit. **Expired** means ingestion at or after deadline. **Pruned** means removed from live work. **Backlog** means incomplete by the observation cutoff. Archive retention remains a separate responsibility. The hypothetical FIFO transport must still enforce a release check after ingestion.
- [Scenario rows](assets/phase-9/scenarios.csv) cover 2 deadlines × 2 speeds × 3 outages × 4 policies. Each row sums to 60. p95 is the nearest-rank 95th percentile of completed ingestion ages, including late and expired arrivals. It excludes backlog and removed jobs. A lower conditional percentile can coexist with more missed opportunities. [480 trace rows](assets/phase-9/trace.csv) show both speeds at the 120-second deadline and 600-second outage. The [timeline](assets/phase-9/queue.svg) uses the 128 kb/s subset.
- These deterministic scenarios isolate serialization and queueing. They omit contention with other stations beyond the specified stream, signal variation, reconnect negotiations, packet loss, inference error, review queues, provider delay distributions, handset behaviour and travel. The 40-second allowance is a scenario assumption, unrelated to the measured Jhargram interval. No uncertainty intervals or population success rates can be inferred.

### Additional checks

[Shared failures](assets/phase-9/shared.csv) use shared outage probability q and conditional independent miss probabilities a and b. Marginal misses are q + (1−q)a and q + (1−q)b. Multiplying these marginals ignores dependence. The joint miss probability is q + (1−q)ab. The [bars](assets/phase-9/shared.svg) start at zero with 14 SVG units per percentage point. Real-world joint misses require paired observations on the same opportunities.

[Decision cases](assets/phase-9/gates.csv) check twelve pure-function expectations for origin, time, location, approval, duplicate and changed exposure. Age uncertainty uses a hypothetical 120-second boundary. A test candidate is only a result label. These examples do not run the original sixteen operational drills, exercise a provider or implement the incident database.

[Message examples](assets/phase-9/messages.csv) count GSM basic characters in the specific English draft and UTF-16 units in the Malayalam draft. The illustrative limits are 160/153 and 70/67 for single/concatenated messages. A production estimator must handle GSM extension characters, provider transformations and template variables. Field reviewers must approve wording in both languages.

### Product scope alignment (29 December 2026)

The owner-approved [warning scope](../../CORE.md#warning-initiation-and-response) adds manual initiation by authorized officers alongside automatic live-camera warnings. The original simulations evaluate camera transport, not manual reporting, role permissions or dispatch authority; test both pathways separately before operational use.

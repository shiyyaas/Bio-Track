# Phase 4 · Evidence, licences and cost assumptions

[Report](phase-4-competitors.md) · [Source register](assets/phase-4/sources.csv) · [Search log](assets/phase-4/search.csv) · [Proposed trials](phase-4-trial.md)

## Kerala-specific follow-up (29 December 2026)

The [local solutions companion](phase-4-kerala-solutions.md) adds a targeted web search of Kerala institutional and government sources, historical official reports and one news report. See the [source register with access and reuse limits](assets/phase-4/kerala-sources.csv) and [executed searches](assets/phase-4/kerala-search.csv). No exhaustive screening total was recorded. Full text or indexed excerpts were used as explicitly documented; authenticated product functions, APIs and current operational status were not tested. The local sources supplement rather than alter the original international comparison and calculations.

The expanded [Phase 4b methods](phase-4-kerala-methods.md), [study](phase-4-kerala-deep-dive.md) and [asset bundle](assets/phase-4-kerala/) were restored from the research branch. Their original evidence remains distinct from this initial search and from the later reuse investigation.

## Scope and evidence strength

Desk review on 28 December 2026 using the workspace clock. Earlier studies covered regional survey practice, incident response, data rights and model concepts. The remaining decision was whether existing workflows could already serve BioTrack. We included named alternatives from the Phase 3 discussion and added overlapping platforms and integration options found in their documentation. Hardware, software components and operating programmes have different roles.

Ten OpenAlex Works queries used default relevance order and the first 15 records per query without language or date filters. The 150 results contained 118 distinct DOI or fallback record identifiers. These are retrieval totals. Selected titles and seven indexed abstracts informed this review. We excluded unrelated keyword matches, duplicate publications and title-only claims. The source register also lists documentation, repository files, nine pinned implementation references and four earlier Phase 2 sources. This is a targeted comparison, not an exhaustive market census.

**Reading the matrix.** Each populated capability cell references a source. Empty means outside scope or not verified in the reviewed material. Offline review includes local desktop analysis. Species AI includes supported external classifiers. Human review includes manual labelling or reviewing results. Grouping includes time-based episodes. Camtrap DP means documented export, not verified lossless interchange. Maps include spatial display. Alerts include operational warnings. Health includes fleet status. The SVG renders populated cells directly without weights. Gundi and MegaDetector appear with no marks because transport and broad-class detection are separate functions.

- **Implementation evidence** — Static inspection of selected files at AddaxAI desktop commit `7fcf43fc76e510a18ac17943a15080d843d16461` and Connect commit `19de15d787723cafb000c1066444c48795968432`. Findings describe those paths. No production release mapping, live behavior, throughput or absence of safeguards elsewhere is inferred.
- **Product evidence** — Feature and pricing statements describe advertised capabilities. No credentials, installations, purchase, field uploads, messages or hands-on usability tests. Additional evidence for WPS was limited to public page summaries. Wildlife Insights and Conservation AI sites, TRAPPER and Camelot help pages, and the linked WII and NTCA pages were inaccessible or incomplete. We used publications and alternate official sources where available. Current terms for those systems remain open questions.
- **Field evidence** — See [Phase 2](phase-2-conflict.md) for the Indian trials and reporting infrastructure. Do not use the trial and the vendor's similar delivery claim as independent replications. A timestamp on a phone is not an incident outcome.
- **Reuse** — The comparison, diagram, calculations and blank trial sheet are original analysis. Other parties retain rights to their pages, photos, brand assets and code. Links and source IDs identify the material examined. No product screenshots or source files are redistributed.

## Licence and procurement checks

| Component | Evidence | Implication |
| --- | --- | --- |
| AddaxAI and Connect | AL and ACL, MIT | Retain notices when redistributing. Check dependencies and model weights separately. |
| Timelapse | TL1, GPLv3 or later from version 2.5.3.0 with additional permission for listed components | Read the accompanying notices and distribution obligations before modifying or bundling. |
| TRAPPER core | TRL, GPLv3 or later | Assess obligations for any distributed modifications. Hosting and maintenance remain local costs. |
| MegaDetector and SpeciesNet | ML, MIT repository. SL, Apache 2.0 repository | Check the exact downloaded model, runtime and data terms separately. Preserve version, checksum, attribution and usage scope. |
| Animl | AL1 and AL2, TNC Limited License | The inspected terms restrict commercial, promotional and other uses. Public source access alone does not clear reuse. |
| Hosted services | TF, EF and programme-specific terms | Obtain written details on data region, subprocessors, originals, deletion, export at exit, licence to train on uploads, support and availability in India. |

## Illustrative cost comparison for ten cameras

These two scenarios have different equipment and support boundaries. They are **partial USD examples**, unsuitable for a procurement ranking. The [CSV](assets/phase-4/cost.csv) uses blank for an excluded SIM amount. Prices can change.

| Line | [Connect self-hosted illustration](https://addaxdatascience.com/addaxai-connect/) | [Nightjar Field list pricing](https://nightjar.tech/pricing) |
| --- | ---: | ---: |
| Hardware | 10 × $150 = $1,500 | 10 × $799 = $7,990 |
| Monthly service or hosting | $50 | $29 base + 3 × $16 + 7 × $14 = $175 |
| SIMs | 10 × $6 per month using the vendor's Netherlands example | Excluded, billed separately |
| Additional yearly domain | $10 | No separate domain assumed |
| First-year subtotal | $1,500 + 12 × ($50 + $60) + $10 = **$2,830** | $7,990 + 12 × $175 = **$10,090** before connectivity |

Nightjar Field advertises a pooled allowance of 1,500 detections per camera per month and one-year retention. Check overages, Indian availability, support and [hosting terms](https://nightjar.tech/faq). Connect's illustrative server has no verified capacity for this workload. Obtain a like-for-like local quote for field power, weather protection, travel, installation, taxes, connectivity, spares, storage, backups, server administration, review labour and duty coverage. Compare cost per active station-month and cost per timely verified decision alongside the no-purchase baseline.

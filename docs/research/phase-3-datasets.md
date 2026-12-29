# Phase 3 · Wildlife data for Kerala and the Western Ghats

**Decision** — Proceed with public-data experiments on import, label review and detection. Reserve Kerala performance claims for independently sampled local deployments. This search found useful regional evidence but did not verify a downloadable Kerala camera-trap archive containing consecutive triggers, blanks, infrared imagery, deployment histories and verified species labels together.

[20-group coverage matrix](assets/phase-3/coverage.csv) · [Dataset catalogue](assets/phase-3/catalogue.csv) · [Methods and licence audit](phase-3-methods.md) · [Collection and validation plan](phase-3-acquisition.md) · [Species name, status and schedule audit](phase-3-species-audit.md)

## What is available?

![Kerala GBIF image-linked records alongside global WCS camera sequences for twenty wildlife groups](assets/phase-3/coverage.svg)

The left column counts GBIF occurrences carrying a still-image link and a Kerala state label. The right counts distinct inferred sequence IDs in the Wildlife Conservation Society (WCS) archive for exact labels. The scales differ. Each bar starts at zero. Neither series measures abundance. See the [WCS breakdown](assets/phase-3/wcs-summary.csv).

### Kerala · Where species references exist

Across the 20 selected taxon queries, **2,872 image-linked occurrence records** appeared. Of those, 2,871 were classified as human observations and one as a preserved specimen. None was explicitly coded as a machine observation. These metadata categories cannot rule out a camera-origin photo submitted by a person. They also cannot establish that a photo depicts a wild individual, a unique encounter or a usable model example.

| BioTrack question | Local records with still imagery | Decision |
| --- | --- | --- |
| Can we train an elephant alarm? | Asian elephant 367, wild boar 117 | Inspect examples for identity and background. No representative sample of approaches, empty triggers or response times. |
| Can we validate large cats? | Tiger 22, leopard 9 | Too little evidence about independent sites, wild status and night coverage. Keep uncertain large cats in expert review. |
| How well are endemic mammals represented? | Lion-tailed macaque 58, Nilgiri tahr 259, Nilgiri langur 283, Nilgiri marten 8 | Prioritize habitat-specific validation. A canopy photograph and a ground-camera detection answer different questions. |
| Which Phase 1 taxa are underrepresented? | Small Indian civet 3, stripe-necked mongoose 25, leopard cat 0 | All three appeared in five regional studies. Zero returned records for leopard cat cannot establish local absence. |
| Can we include forest birds? | Malabar grey hornbill 397, great hornbill 75 | Useful leads for a reference guide. Require independently labelled footage at the intended camera height for automated recognition. |

The all-taxa Kerala query returned 260,115 records, of which 254,891 came from [iNaturalist Research-grade Observations](https://doi.org/10.15468/ab3s5x). It includes plants and other organisms. All 195 records returned by adding the machine-observation filter belonged to [Smithsonian NMNH](https://doi.org/10.15468/hnhrg3). No inference about camera provenance follows from that filter alone. The [exact API calls](assets/phase-3/search.csv) preserve scope.

**Rights matter at the photograph level.** In a convenience sample of 129 records across seven target groups, 15 of 246 still-image entries had different licence families from the enclosing occurrence. Some CC0 records linked to CC BY-NC photos. Never use a dataset-level licence as permission for every file. [Audit and caveats](phase-3-methods.md).

### Kerala Bird Atlas · Distribution and effort

The [Kerala Bird Atlas 2015–2020](https://doi.org/10.5061/dryad.zpc866t8g) describes over 300,000 records, 380 species and about 25,000 checklists. Its analysis retained 361 species after nocturnal and pelagic exclusions. Seasonal sampling covered January–March and July–September. The authors flag gaps in high-elevation southern Western Ghats coverage.

Use checklist effort and season to contextualize observations and prioritize missing sites. Do not label an animal photo using an atlas cell or suppress an unexpected observation. The [functional diversity study](https://doi.org/10.5061/dryad.5x69p8d4m) and [habitat suitability study](https://doi.org/10.5061/dryad.ncjsxksvp) reuse atlas data. They cannot supply two independent evaluation sets. CC0 appears in the records. The original archive contents could not be inspected.

### Western Ghats · A real camera-derived dataset with no attached images in GBIF

The [Nature Conservation Foundation Valparai seed-plot dataset](https://doi.org/10.15468/utzvkm) covers January–August 2020 in Tamil Nadu. Direct GBIF facets confirmed **748 machine observations and 31 human observations**, totalling 779. The media facet was empty. A separate machine-only species query matched 124 records across 11 of our 20 groups, including 69 brown palm civet, 21 sambar, 18 Nilgiri langur and four leopard cat records.

This is useful for testing taxonomic imports, mixed observation methods and the difference between a detection and a media file. Seed plots near fruiting trees select for particular visitors. They cannot establish a typical trail encounter rate. The [related Dryad study](https://doi.org/10.5061/dryad.tht76hf20) should be checked for shared observations before any split.

Two additional Dryad releases have inspectable file inventories.

- [Anamalais seed fates](https://doi.org/10.5061/dryad.qv9s4mwd5) lists four CSV files, including a camera visitor table. Useful for structured ecological records.
- [Coffee agroforest and rainforest mammals](https://doi.org/10.5061/dryad.w3r228172) lists 11 files, including Mammal_detections.csv, CT_attributes.csv, analysis scripts and a readme. The study contrasts coffee fruiting and non-fruiting periods in 2023–24. This is the most promising table pair for testing detection-to-deployment joins. Check column keys, effort, gaps and event definitions first. File bodies were unavailable. Neither manifest listed raw photographs.

### Regional photographs worth pursuing

Nature Conservation Foundation releases deposited by Raman and colleagues describe field observations collected through mobile applications. The following are **catalogue claims** verified in DataCite metadata. The linked photos were not downloaded.

| Release | Listed photographs | Caution |
| --- | ---: | --- |
| [Valparai and Anamalai 2020–23](https://doi.org/10.5281/zenodo.11903722) | 60 | Includes some reptiles |
| [Valparai and Anamalai 2024](https://doi.org/10.5281/zenodo.13910696) | 23 | Includes some observations outside that landscape |
| [Central and southern Western Ghats 2023–25](https://doi.org/10.5281/zenodo.18910401) | 73 | Multiple source projects and overlapping dates |
| [Central and southern Western Ghats 2025–26](https://doi.org/10.5281/zenodo.18934220) | 77 | Check version and the earlier DOI cited inside the description |

All four records declare CC BY 4.0. Inspect individual credits and sensitive metadata before use. Do not sum these into a unique photograph count. Check for duplication against the [4,139-record GBIF collection](https://doi.org/10.15468/yv8qss). The [335-record hornbill survey mammal dataset](https://doi.org/10.15468/679fx9) explicitly spans Kerala and four other states. Its line transects are a separate sampling method.

## External camera imagery · What the files actually contain

We inspected **1,369,991 WCS image metadata rows** and the corresponding annotation table, without downloading the photographs. Nine exact target labels matched. No image row carried an Indian country code.

| WCS label | Images | Inferred sequences | Location IDs | Recorded countries |
| --- | ---: | ---: | ---: | --- |
| Asian elephant | 325 | 175 | 78 | Indonesia |
| Tiger | 321 | 181 | 109 | Indonesia, Laos |
| Leopard | 470 | 226 | 134 | Kenya, Laos, Tanzania |
| Wild boar | 1,398 | 837 | 295 | Bolivia, Indonesia, Laos |
| Small Indian civet | 88 | 61 | 17 | Laos, Madagascar |
| Leopard cat | 246 | 206 | 95 | Indonesia, Laos |
| Dhole | 185 | 90 | 36 | Indonesia, Laos |
| Sambar | 617 | 402 | 175 | Indonesia, Laos |
| Gaur | 3 | 3 | 3 | Laos |

[WCS Camera Traps](https://lila.science/datasets/wcscameratraps) infers sequences from timestamps. An image can inherit an animal label from another frame. Human images are withheld even though metadata contains human labels. Inspect unexpected country–taxon pairings and individual frames before use. [iWildCam 2022](https://lila.science/datasets/iwildcam-2022/) derives from WCS. Training on all WCS then claiming independent generalization on iWildCam would risk leakage.

[Saola Working Group](https://lila.science/datasets/swg-camera-traps) offers 2,039,657 images in 436,617 sequences from 982 locations in Vietnam and Laos. Its class file lists 234,736 Eurasian wild pig, 74,459 sambar and 266 leopard cat images. It also lists problem, blurred, ignore and empty separately. Preserve these distinctions. There are 101,659 boxes on 88,135 images. Unboxed frames require review before treating them as negatives.

**Why the blank-rate assumption matters.** SWG reports approximately 12.98% empty images, WCS roughly half and [Caltech](https://lila.science/datasets/caltech-camera-traps) about 70%. Selection and annotation policies differ. None gives a Kerala trigger-level rate. Measure that with the [baseline protocol](01-baseline.md).

## Recommended order of work

| Priority | Source and task | What would establish readiness |
| --- | --- | --- |
| 1 | WCS and SWG for offline triage and label review | Confirm permitted files, inspect frame truth, separate site groups, report external results only. |
| 2 | NCF and Dryad for survey import, atlas for geographic context | Verify event identifiers, sampling methods, downtime and effort before calculating rates. |
| 3 | Authorized Kerala deployments for field evaluation | Include complete trigger streams, wet-season and infrared footage, reviewed blanks and held-out sites. |
| 4 | Video and response evidence | Obtain local continuous bursts with tracks, plus separately authorized time-linked incident records. Image folders cannot establish reliable counting or warning lead time. |

Keep the [Phase 2 pilot](phase-2-pilot.md) isolated. No source here supports an operational emergency threshold. The [acquisition plan](phase-3-acquisition.md) specifies what to obtain and how to evaluate it.

# Phase 6 · Evidence and reproducible label audit

[Findings](phase-6-identification.md) · [Trial](phase-6-trial.md) · [Source URLs and hashes](assets/phase-6/sources.csv)

## What changed since Phase 4?

[Phase 4](phase-4-competitors.md) left the regional label map and licensing open. The AddaxAI catalogue's expandable model details resolve the public label list and advertised terms. We read the published page data for IND-ADS-v1, including the filename final-20260521.pt. No weight file was retrieved. The internal output order, taxonomic definitions, training locations and final deployment permission still need confirmation.

This targeted review followed repository citations, code and model documentation. We checked primary papers for the specific comparisons below. A Europe PMC search for [SpeciesNet AND camera trap](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=SpeciesNet%20AND%20camera%20trap&format=json) returned ten records. The DeepFaune New England appendix offered a matched-crop comparison. OpenAlex's shared quota was exhausted. Three [Exa discovery queries](assets/phase-6/search.csv) also reached the public rate limit and supplied no evidence. This search cannot establish the absence of additional Indian evaluations.

| Evidence in source register | What was checked | Limit |
| --- | --- | --- |
| gadot, H | Crossref abstracts on cropping and independent platform evaluation | Supports workflow comparisons only |
| beery, wilds | Caltech Table 1 and iWildCam2020-WILDS appendix | Different classes, locations and metrics |
| D | [DeepFaune New England](https://pmc.ncbi.nlm.nih.gov/articles/PMC12617260/) methods and appendix | Regional validation on North American crops |
| bio2, bio, idle | NeurIPS Tables 1 and 7, appendix F.4, model and benchmark cards | No local IR or monsoon test |
| cal | [Guo et al.](https://arxiv.org/abs/1706.04599) on temperature scaling | General calibration method, needs local validation |
| cam | [Camtrap DP observations](https://camtrap-dp.tdwg.org/data/#observations) | Export fields, separate internal review history needed |

## Reproduce the metadata comparison

Use Python 3.10 or later and a scratch directory. The [source register](assets/phase-6/sources.csv) names seven inputs with SHA-256 digests. Save each URL under the exact file name in the first column, including the extensionless mapping and zoo. Keep the Phase 3 coverage table from the same checkout. The script reads the catalogue as text, never executes it and writes coverage.csv in the working directory.

```sh
assets=/path/to/Bio-Track/docs/research/assets/phase-6
python3 "$assets/audit.py" /path/to/inputs
diff -u "$assets/coverage.csv" coverage.csv
```

- [audit.py](assets/phase-6/audit.py) reads 2,498 rows for 4.0 and 2,509 for 4.1. These include higher taxa and special categories. Match lowercased genus plus species from the Phase 3 target column. Alternate names in its GBIF column added no missing match on inspection. A change of genus or a split still requires expert adjudication. Treat Bos gaurus and the previous Bos frontalis lookup separately.
- Construct the rule key from class through species, following taxonomy_utils.py. For IND with no state, test country allow and block lists following geofence_utils.py. A listed match means explicit inclusion. An empty cell means no exact label. No geographic probability is estimated. The release taxonomies also include ancestors used for rollup. They cannot substitute for output heads.
- Pair 4.0 rows with the official 4.0-to-4.1 mapping by index per make_4_0_to_4_1_mapping.py. Ratufa is a genus. Its mapped row conveys less information than the original species record. The mapping file contains no tahr species output. Check release availability separately from repository files.
- Sum exact binomial rows within each 4.0.1a classifier card split. An empty value means there was no matching row. Counts are images, with no inference about distinct passages or camera nights.
- For IND-ADS-v1, verify 40 unique catalogue entries. Apply the explicit manual dictionary in the script. Elephant and wild pig are provisional matches. Palm civet, langur and birds cannot resolve the respective target species. A generic false detection label cannot identify an unfamiliar taxon. No independent biological authority has validated these common-name assignments.
- [Coverage chart](assets/phase-6/coverage.svg) uses the two IND columns and regional interpretation from [coverage.csv](assets/phase-6/coverage.csv). Count rows once per column. Intersection is 12, union is 14 and 20 − 14 = 6 unresolved by either exact list. [Location data](assets/phase-6/location.csv) preserve top-1 error. [Transfer bars](assets/phase-6/transfer.svg) use five SVG units per percentage point from [transfer.csv](assets/phase-6/transfer.csv), starting at zero. Means use equal dataset weights. Plotted one- and five-shot values are means, with uncertainty available in Table 7. Differences are descriptive.

## Code inspection and reuse

The Google sources are pinned to [3688c34](https://github.com/google/cameratrapai/tree/3688c34a89db911fa9f43251b62811da8d3991c3). In classifier.py the always-crop path accepts one crop per supplied box and can yield none. The older model card describes a top-box workflow. Record both the actual boxes passed and the outputs returned. The inspected ensemble_prediction_combiner.py includes an animal branch with classification score above 0.65 and detection score above 0.2, plus other branches, geographic processing and taxonomic rollup. These are implementation details. They establish no safe alert threshold. Preserve full ancestor scores where available because truncated top candidates can change aggregated mass.

The Google code repository carries Apache 2.0. Check individual [Kaggle checkpoint](https://www.kaggle.com/models/google/speciesnet) terms and [detector dependencies](phase-5-methods.md) independently. The BioCLIP 2 card identifies MIT. The regional catalogue credits Wildlife Conservation Trust and links [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). Confirm noncommercial scope before operational use. Catalogue assets can rotate. If a digest fails or URL expires, document the new revision and compare label changes before updating the audit.

The two plots and audit code are original. Tables summarize factual metadata or credited paper measurements. Publisher text, third-party graphics, model weights, full catalogue files and dataset media stay at source. No blanket redistribution permission is assumed. No identifiable media, field coordinates or model inference were used.

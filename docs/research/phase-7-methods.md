# Phase 7 · Evidence, calculations and limits

[Report](phase-7-ecology.md) · [Field protocol](phase-7-protocol.md) · [Sources](assets/phase-7/sources.csv) · [Search log](assets/phase-7/search.csv)

## Evidence selection

Targeted review on 29 December 2026 UTC. We reviewed [CORE](../../CORE.md), research and evidence indexes, Git history, the [Phase 1 field guide](phase-1-field.md), [Phase 4 event logic](phase-4-competitors.md), [Phase 5 tracking](phase-5-detection.md) and [Phase 6 label audit](phase-6-identification.md). Earlier work established the need to reconcile event counts and effort. This study adds diversity and composition calculations, station accumulation, time-of-day sensitivity and rules for ecological inference.

Three Exa public searches returned rate limits. The log records those queries and three Europe PMC searches with up to 35 results per query, no date filter. We filtered 86 distinct records by DOI or record ID using titles and topic, then inspected selected methods and results. These searches supplement direct DOI, documentation and code checks. Underwater traps, invertebrate imaging and unrelated clinical or sensor studies were outside scope. The log counts returned records subjected to title filtering, not full-text reviews. The study cannot establish a statewide operating procedure or exhaustive literature coverage.

| Evidence | Scope and limits |
| --- | --- |
| [Wayanad](https://doi.org/10.11609/jott.3651.10.1.11218-11225) and [Nelliampathy](https://doi.org/10.11609/jott.7012.13.11.19466-19474) | Indexed abstracts and Phase 1 synthesis. No reconstruction of Kerala effort or hourly observations. |
| [Tanwar et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC8630032/) | Full text, methods, results and Table 1. Ranthambhore, Rajasthan. Trail cameras deployed October–December 2018. Different flash, placement and duration limit transfer. |
| [Bajaru et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC7577471/) | Full-text sampling and occupancy sections. Mumbai region, mixed methods and seasons. |
| [Broadley et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC6953673/) and [McKibben et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC8293720/) | Movement confounding and visually similar chipmunk identification. Mechanisms relevant to interpretation, no Kerala parameter transfer. |
| Chao and Jost, Chao et al., Baselga, Rowcliffe et al. | Crossref abstracts and associated method documentation. Ridout and Linkie citation checked through metadata and the overlap manual. |
| camtrapR 3.1.1 | [recordTable](https://github.com/cran/camtrapR/blob/4e8b879b9a9d95de749d667b49df430cfedf68da/R/recordTable.R) describes two gap references. [cameraOperation](https://github.com/cran/camtrapR/blob/4e8b879b9a9d95de749d667b49df430cfedf68da/R/cameraOperation.R) describes noon assumptions for date-only boundaries and explicit timestamps. [detectionHistory](https://github.com/cran/camtrapR/blob/4e8b879b9a9d95de749d667b49df430cfedf68da/R/detectionHistory.R) describes eligibility of partial occasions. Preserve imputation flags. |
| vegan, iNEXT, overlap, activity, unmarked and Camtrap DP | Reference material for indices, sample inputs, estimators and exchange. No R packages were run or selected for production. |

## Reproduce the calculations

Run from a fresh scratch directory with Python 3.10+ and the standard library. Only the two input CSVs beside the script are read. Outputs use the current directory. This is arithmetic on published aggregates and fictional records, with no media, training, software build or deployment.

```sh
assets=/path/to/Bio-Track/docs/research/assets/phase-7
python3 "$assets/analyse.py"
for f in diversity.csv accumulation.csv rates.csv hourly.csv accumulation.svg sensitivity.svg hours.svg maps.svg
do
  diff -u "$assets/$f" "$f"
done
```

### Published study calculations

[Input](assets/phase-7/ranthambhore.csv) contains the first 19 Table 1 rows, the complete large carnivore, small carnivore and herbivore groups. We retained the authors' row names, removed scientific-name suffixes and treated dashes as no records for that design. We excluded the entire heterogeneous Others and Domestic groups. The selected taxa are a fixed demonstration subset. The published matched-list similarity calculation instead uses the authors' full matched totals of 25, 25 and 23 shared.

The [script](assets/phase-7/analyse.py) computes diversity from independent event counts. It computes expected richness at m locations by summing **1 − C(N − fᵢ, m) / C(N, m)** across taxa. Here N is the sampled location count, fᵢ is the taxon's spatial capture count and C counts combinations. The ratio is the chance of sampling only locations without the taxon when drawing m distinct locations uniformly. This is finite-sample interpolation conditional on those records. The endpoint equals the number of taxa with positive frequency. See [vegan specaccum](https://vegandevs.github.io/vegan/reference/specaccum.html).

Marginal frequencies suffice for the expectation. They do not recover the actual order, matched subset, co-occurrence matrix, site-specific effort or a paired station bootstrap. We therefore omit uncertainty ribbons and significance tests. The paper reports 106 trail locations operated for 25 days and 3,537 trap-days while describing paired station effort. A literal 106 × 25 gives 2,650 station-days. Random placements report 31 locations, 40 days and 1,035 trap-days. Deployment-level histories are needed to resolve these figures. We did not substitute nominal duration or reverse-engineer missing dates from rounded rates. The event definition generally joins successive same-species records less than 30 minutes apart when individual identity is uncertain. The separate 10-minute group-size rule is inapplicable to the event table.

### Fictional sensitivity experiment

[Input](assets/phase-7/example.csv) uses four single-device stations, a common midnight IST start, a 96-hour schedule and integer minute offsets for reviewed single-taxon records. A and D worked 96 hours, B worked 48 with 48 unknown, and C worked 72 followed by 24 confirmed inactive. D had no records. The alternative scenario treats B's remaining hours as active with the same event count. It is a sensitivity scenario, not a bound on missing detections. All operating periods happen to be multiples of 24 hours. The example cannot test differential night downtime or count unresolved field observations.

The previous-observation reference advances at every record. The retained reference advances only when an event begins. Gaps are inclusive at 15, 30 and 60 minutes. Each event contributes one start to its local hour. Pool counts and active hours before dividing. Inputs are sorted and restricted to confirmed hours. The two effort scenarios, two anchors and three intervals yield 12 pooled estimates, 48 station estimates and 288 hourly bins.

[Accumulation](assets/phase-7/accumulation.svg) plots expected taxa by station count. [Interval bars](assets/phase-7/sensitivity.svg) start at zero. [Hourly bars](assets/phase-7/hours.svg) use integer event counts. [Station maps](assets/phase-7/maps.svg) use a fixed fictional layout with four color categories for zero, positive through 100, above 100 through 200 and above 200. All graphics are generated by the same script.

## Attribution and reuse

The Ranthambhore extract and derived graphs adapt factual data from K. S. Tanwar et al., “Camera trap placement for evaluating species richness, abundance, and activity,” Scientific Reports (2021), [DOI](https://doi.org/10.1038/s41598-021-02459-w), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes include row and column selection, handling of dashes, calculated indices and redrawing. No original photographs or article figures were copied. The synthetic data and graphics are original. camtrapR lists GPL ≥2, and the reviewed overlap, iNEXT and unmarked manuals list GPL ≥3. The activity manual lists GPL-3. External documentation, articles and code are linked and summarized. No third-party code or field-level identifiers are redistributed.

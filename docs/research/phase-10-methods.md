# Phase 10 · Evidence and reproducibility

[Findings](phase-10-edge.md) · [Protocol](phase-10-protocol.md) · [31 sources](assets/phase-10/sources.csv) · [Search log](assets/phase-10/search.csv)

## Evidence boundary

Targeted review on 29 December 2026 UTC. Prior work covered detection trials, species classification, ecological effort, spatial privacy and alert delivery. The gap was the physical capture path and its power, storage and service constraints.

Exa returned seven records for one hardware query. Two queries reached its rate limit, including the Kerala tender query. Three Europe PMC searches returned 96 records across the retrieved pages, 84 unique by DOI or record identifier. The broad PIR search was truncated to 40 of 96. These counts describe retrieval. This is a selective review without exhaustive screening or pooled effect estimates.

Prioritize directly described trigger timing, placement, power boundaries and field failures. Exclude unrelated applications from performance comparisons. Use manufacturer documentation for interfaces and operating modes, never as a field benchmark. The deer paper is a preprint. The Rahman DOI is a discovery lead only. No performance numbers were extracted from its snippet. No verified Kerala procurement prices, deployment inventory, station load traces or local model timings were available in this review.

The source register groups primary documents by key. Hardware keys pi through sd support the shortlist and media checks. See power for the version-specific Jetson mode table, rpi for USB limits, guide for IMX500 conversion and ort and trt for runtime evaluation. Weather, NIST and camera requirements support the proposed protocol. Field report and PMC keys support the observations in the study. All external papers, manuals, standards and vendor materials are linked and summarized in original words. Rights remain with their holders. No third-party figures, weights, code, raw research records or footage are redistributed. Search results are recorded as query metadata only.

## Solar replay

[Input manifest](assets/phase-10/solar-inputs.csv) provides public regional query points and checksums. These coarse proxies describe areas, never trap coordinates. NASA POWER Daily API v2.10.6 accessed 2026/12/29, renewable energy community, ALLSKY_SFC_SW_DWN, SYN1DEG solar data, approximately one-degree grid, local solar time. Local solar days differ from Indian civil days. Each series contains 1,827 daily horizontal irradiation values in kWh/m²/day from 1 January 2020 through 31 December 2024 with no negative fill values. Collapse identical Wayanad and Silent Valley series before analysis. Monthly means pool all days of each calendar month across years.

The data was obtained from National Aeronautics and Space Administration (NASA) Langley Research Center's Prediction Of Worldwide Energy Resources (POWER) project funded through the NASA Earth Science Division.

[POWER attribution and public use guidance](https://power.larc.nasa.gov/docs/referencing/) requests acknowledgement and notification of publications or redistribution. This repository includes derived summaries, original charts, calculations and query links. No notification was sent. Follow the guidance for subsequent publication.

For each of three unique series, cross constant loads of 1, 4, 8 and 15 W with arrays of 50, 100, 125, 200 and 400 Wp, access fractions 0.25, 0.5 and 1 and usable reserves of 1, 3 and 5 days. The 540 scenarios have no probability weights.

- Divide daily irradiation by 1 kW/m² to obtain equivalent sun hours. Multiply by array Wp, access fraction and a fixed 0.70 conversion factor to estimate Wh available to the load. All design parameters are illustrative.
- Begin full at 24 × load W × reserve days. Add the day's harvest during one 12-hour light step and zero during the dark step. Subtract 12 × load W each step before clipping to capacity and zero. Track overflow and unserved demand. Carry state continuously through year boundaries.
- Count a day once if total unserved energy exceeds 1e−8 Wh. Report longest consecutive run, aggregate missing Wh and fraction of total demand. Check initial storage plus harvest equals served demand plus spill plus final storage. The script includes zero-sun and surplus checks.
- Initial full charge is optimistic. Fixed day length, within-step averaging and constant demand hide startup surges, timing of cloud cover, thermal losses, partial shading, battery cutoffs, degradation and load shedding. A deficit day cannot be converted to outage hours or missed wildlife. Replace regional values with [plane-of-array measurements or modelling](https://pvpmc.sandia.gov/) and hourly local traces before design approval.

## Workload and reproduction

For each trigger count N and night share f, still energy in Wh/day is 24 × 0.15 + N × (30 + 12f + 0.10 × 20) / 3,600. Clip energy is deliberately blank. Daily original MB equals N × 1.8 or N × 6. Required nominal GB = daily MB × 30 / 800. Retention days = 128,000 × 0.8 / daily MB. Preview MB = N × 0.1 × 0.03 × 30. No assumption about the proportion of actual animals is needed.

Download each manifest URL into a separate input directory under its exact file column name without an extension. Use Python 3.10+ with assertions enabled. The [calculation script](assets/phase-10/sizing.py) hashes the sorted compact JSON daily dictionary using SHA-256, excluding mutable service metadata. A mismatch requires reviewing revision history and preserving the original results. The [chart script](assets/phase-10/figures.py) reads the derived tables. From the repository root, with INPUTS set to the absolute input directory, run the document calculations in an empty directory.

```sh
assets="$PWD/docs/research/assets/phase-10"
cd "$(mktemp -d)" || exit 1
python3 "$assets/sizing.py" "$INPUTS" || exit 1
python3 "$assets/figures.py" || exit 1
for file in months.csv energy.csv load.csv season.svg shortfall.svg
do
    cmp "$file" "$assets/$file" || exit 1
done
```

Outputs are [monthly values](assets/phase-10/months.csv), [energy scenarios](assets/phase-10/energy.csv), [trigger scenarios](assets/phase-10/load.csv), [season chart](assets/phase-10/season.svg) and [shortfall chart](assets/phase-10/shortfall.svg). These are document calculations only. No model build or hardware test is implied.

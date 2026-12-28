# Phase 5 · Evidence and reproduction notes

[Study](phase-5-detection.md) · [Source register](assets/phase-5/sources.csv) · [Query log](assets/phase-5/search.csv)

## Evidence selection

This targeted review builds on the [Phase 3 metadata audit](phase-3-methods.md) and [Phase 4 comparison](phase-4-competitors.md). Ten OpenAlex Works queries returned 185 records at up to 20 per query, 159 distinct using DOI where available and OpenAlex ID otherwise. We screened titles for field failure modes, burst counts, association and deployment constraints. Fishing traps, unrelated tracking tasks and aerial-only studies were outside scope. Ranking and the result cap can omit relevant literature. The query log records counts and selected abstract IDs. A rerun may change as the index evolves.

Use the IDs in the register to trace each evidence layer.

- Q00, Q01, Q23, Q60, Q70 and Q82 are abstract-level leads. They support specific observations within their stated conditions. Full sampling methods and error distributions remain to be checked before adopting a protocol.
- PT Table 1 supplies the burst comparison. AT Table 4 supplies the video comparison. PY describes ByteTrack association. J4 revisits the visibility experiment from Phase 2. Keep species, ground truth, metric and capture cadence attached to each comparison.
- M5 supplies the model ratios. MD supplies informal speed estimates. MR identifies checkpoint aliases. BY, BO, OC, BT, BS, UB and ULT distinguish algorithm descriptions from code paths and defaults. HOT documents the tracking metric implementation. RT, Y, YO, SA, GD and FA identify alternatives. The 24 repository references use commit-specific URLs. No package installation or model execution was required.

## Repeat the routing analysis

Download the three ZIP links from the register as labels.zip, a.zip and b.zip into one directory. From an empty scratch directory, run the following with Python 3, assertions enabled and several GB of available RAM. The script expands the roughly 838 MB metadata JSON in memory and writes routing.csv in the working directory.

```sh
python3 /path/to/Bio-Track/docs/research/assets/phase-5/audit.py /path/to/archives
diff -u /path/to/Bio-Track/docs/research/assets/phase-5/routing.csv routing.csv
```

1. Verify SHA-256 values in [audit.py](assets/phase-5/audit.py). LI documents the public raw predictions. The archives contain v5a.0.0 and v5b.0.0 results. MR maps the inspected v5a alias to v5a.0.1 and Redwood to v1000.0.0. Record exact weight hashes in future runs.
2. The [WCS release](phase-3-datasets.md) has 1,369,991 metadata records with access restrictions including withheld human imagery. Use only the animals partition covered by both archives. Both yielded identical sets of 1,207,338 unique readable paths. Exclude failures from scoring and verify correspondence with metadata. No species labels enter the calculation.
3. Use maximum published category 1 confidence per path, zero if absent. Apply no repeat-detection removal. A zero can reflect the publisher's score floor. Group by location and inferred sequence ID and take the maximum again. These groups cannot establish independent encounters.
4. At each threshold count both, A only, B only and neither using inclusive comparisons. Disagreement equals A only plus B only. The absolute queue size difference equals the absolute difference of those two cells. Check both totals independently against the [output](assets/phase-5/routing.csv).

LI warns that model training and public archives may overlap. M5 also describes pretraining using v5 predictions on LILA with evaluation locations held out. A new model's agreement with its predecessor may reflect that dependence. Reserve independently annotated local sites. This audit estimates queue membership only. It supplies no local accuracy, timing, encounter rate or evidence for deleting files.

## Figures and reuse

The two SVGs are original plots. In [routing.svg](assets/phase-5/routing.svg) bar length is 494 × sequence disagreement / 16,000. In [burst-counts.svg](assets/phase-5/burst-counts.svg) it is 494 × private MCRMSE / 0.030 using [PT values](assets/phase-5/burst-counts.csv). Both start at zero. [Detector data](assets/phase-5/detectors.csv) transcribe selected numeric comparisons from M5. Credit the original studies for their measurements. OpenAlex metadata are CC0. WCS lists CDLA Permissive 1.0. We assume no separate redistribution permission for prediction files. Only summaries, factual values, original analysis and links are included. Publisher figures, paper text, camera media, model files and third-party code remain at their sources.

ML lists MIT for the MegaDetector repository. M5 separately identifies GPL or AGPL inference dependencies. BL, BOL and OC1 list MIT for the original tracker repositories. UL describes Ultralytics AGPL-3.0 and enterprise options, including considerations for using its tracker implementations. RL lists Apache 2.0 for RT-DETR and SAL lists MIT for SAHI. Recheck the actual deployed code, dependencies, weights, training-data rights and distribution route independently before integration.

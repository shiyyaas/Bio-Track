# Phase 14 · Evidence, sources and reproduction

[Findings](phase-14-testing.md) · [Validation protocol](phase-14-protocol.md) · [Source register](assets/phase-14/sources.csv) · [Search log](assets/phase-14/search.csv)

**Review date 29 December 2026.** This is a desk study. No BioTrack component was built, no model was evaluated, no camera was deployed and no alert was sent. The figures in the study are computed from standards and published methods, not from local data. Treat every acceptance rule as proposed until the Kerala Forest Department and the survey lead agree it.

## 1. What was searched and what changed

[Phase 14](phase-14-testing.md) needed the *methods* of testing and assurance, which earlier phases did not review. Phase 5–7 covered detector and classifier accuracy; Phase 9 covered delivery; Phase 11 covered architecture. None covered how to decide that an implementation meets its intended use. The [search log](assets/phase-14/search.csv) records eight Exa queries across the software-testing, AI-assurance, usability and ecological-validation literatures. The Tavily quota was exhausted before this study and supplied nothing.

The review followed primary standards and peer-reviewed methods rather than blog summaries. Standards were read at their publisher abstracts because the full texts are paid; the study therefore cites their *purpose and scope*, not clause text. Peer-reviewed methods were read through open or accessible copies; where only an abstract was reachable, the study uses the reported direction (for example that RAI precision rises with survey coverage) and does not quote unavailable numbers.

## 2. What each source establishes, and its limit

| Source | Establishes | Limit for BioTrack |
| --- | --- | --- |
| [ISO/IEC/IEEE 29119](https://committee.iso.org/sites/jtc1sc7/home/projects/flagship-standards/isoiecieee-29119-series.html) | Test processes, documentation and design techniques across unit to acceptance levels | Generic; does not name wildlife metrics |
| [ISO/IEC 25010:2023](https://www.iso.org/standard/25010) | Nine product quality characteristics for acceptance criteria | A reference model, not thresholds |
| [NIST AI RMF 1.0](https://nvlpubs.nist.gov/nistpubs/AI/NIST.AI.100-1.pdf) | Trustworthy-AI characteristics; validation definition; disaggregated, representative testing | Voluntary US framework; not a legal standard |
| [Model cards](https://dl.acm.org/doi/10.1145/3287560.3287596) / [Datasheets](https://ai.stanford.edu/~tgebru/papers/datasheets.pdf) | Reporting templates that force disaggregation and provenance | Templates; they do not make a model good |
| [ML Test Score](https://research.google/pubs/the-ml-test-score-a-rubric-for-ml-production-readiness-and-technical-debt-reduction/) | 28 data/model/infra/monitoring tests for production readiness | Google-context tests; adapt, do not copy |
| [SUS](https://hci-studies.org/methods-and-measures/downloads/SUS_Brooke1996.pdf) | A standard 10-item usability score and 0-100 scale | A benchmark; not diagnostic on its own |
| [Shannon et al. 2014](https://peerj.com/articles/532/) | Effort split between sites and occasions drives occupancy precision | US data; direction transfers, numbers do not |
| [Sollmann RAI](https://eprints.ums.edu.my/id/eprint/6242/1/Risky_business_or_simple_solution_.pdf), [Palmer](https://doi.org/10.1111/aje.12566), [Parsons](https://academic.oup.com/jmammal/article/98/6/1547/4430381) | RAI/detection-rate bias and its relation to density | Different species and sites; supports caution, not calibration |
| [Buderer 1996](https://onlinelibrary.wiley.com/doi/10.1111/j.1553-2712.1996.tb03538.x), [Bujang 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10137289/) | Sample size for sensitivity/specificity depends on precision and prevalence | Clinical framing; the arithmetic is the same |

Reuse terms are recorded per source in the [register](assets/phase-14/sources.csv). Standards are copyrighted and paid; the study summarises and links them. NIST output is US-government public domain. Peer-reviewed papers are summarised and cited with DOIs, not redistributed. The SUS instrument is reproduced under its Digital Equipment Corporation notice and is cited rather than embedded.

## 3. How the sample-size figures were produced

[sample_size.py](assets/phase-14/sample_size.py) is dependency-free. It computes the Wilson score-interval half-width for an expected proportion and searches upward for the smallest trial count that meets a target width. It asserts that the chosen count passes the target and that one fewer does not, so the committed table cannot drift silently. It also computes the one-sided 95% upper bound on a failure rate when zero failures are observed, `1 − 0.05^(1/n)`.

Reproduce from the repository root:

```sh
assets="$PWD/docs/research/assets/phase-14"
cd "$(mktemp -d)" || exit 1
python3 "$assets/sample_size.py" || exit 1
for f in sample-size.csv zero-failure.csv sample-size.svg
do
    diff -u "$assets/$f" "$f" || exit 1
done
```

Outputs are [sample-size.csv](assets/phase-14/sample-size.csv), [zero-failure.csv](assets/phase-14/zero-failure.csv) and [sample-size.svg](assets/phase-14/sample-size.svg). The chart plots required trials against expected proportion for four target half-widths; it is illustrative of the arithmetic, not a recommendation for any species.

## 4. What this study cannot establish

- No acceptance threshold is set. A real limit depends on the decision the result feeds and the error the decision-maker can least afford; that is a local agreement, not a literature value.
- The sample-size figures assume independent trials. Camera-trap bursts, paired stations and repeated visits are correlated, so the effective sample is smaller and clustered resampling (by station or visit block) is required for honest intervals.
- The cited benchmarks are from other continents. They bound expectations and warn of site-leakage; they do not predict Kerala recall.
- The quality model and testing standard say *what* to check, not *whether BioTrack should exist*. That remains the field decision set out in [Phase 2](phase-2-pilot.md) and [Phase 9](phase-9-protocol.md).

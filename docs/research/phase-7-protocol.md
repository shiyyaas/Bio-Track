# Phase 7 · Calculation rules and Kerala validation plan

[Study](phase-7-ecology.md) · [Methods and references](phase-7-methods.md) · [Survey field checklist](phase-1-field.md)

This is a proposed analysis contract. Each survey must name its target community, sampling frame, station or device unit, primary time window, encounter rule, review policy and minimum precision before anyone inspects the results.

## 1. Construct the observation and effort tables

1. Register station, deployment, camera configuration, placement purpose, habitat stratum, operating schedule and clock history. Retain original timestamps, UTC instants, correction source and local Asia/Kolkata time. Quarantine unresolved offsets for hourly analysis. Use capture time for historical analysis even if the card arrives months later.
2. Intersect the survey window with scheduled active periods and subtract the union of confirmed outages. Use intervals inclusive at start and exclusive at end. Clip overlapping outages before subtraction. Separate unknown operation, known operation with missing media and unreviewed media. A silent camera could be working. A radio outage can coexist with successful local recording.
3. For single cameras, sum eligible seconds / 86,400 to obtain 24-hour equivalents. For paired views, use the union of working intervals when either view suffices, intersection when both are required. Collapse the same passage across views. Report device and station effort separately. A night-only protocol should publish effective hours and its own standardized night convention. Avoid silently comparing the two units.
4. Link verified species to media, boxes and bursts. Split mixed taxa, reconcile paired detections and preserve counts separately. A herd of five can produce one encounter. Sort by station, taxon and corrected time, choose an anchor and apply the registered gap. Break at relocation and observation gaps where continuity cannot be established. Do not reset solely because of a date change. Assign an event to its start time after grouping across report boundaries.
5. Flag intervals with incomplete review. For a finalized comparison, align the numerator and denominator to the same complete, eligible station periods. Preserve a separate operational-effort total and disclose every excluded interval. Selective removal of hard images can bias results. If missingness could reverse a conclusion, withhold it.

### Relative Abundance Index

For taxon s at station i, let E be eligible independent encounters under the protocol and T active camera-trap nights. For a single camera, **RAI = 100 × E / T**. For a paired station, label the corresponding rate per 100 active station-nights. Publish the gap, reference time, exact-boundary policy, identity overrides, E, T and sampling frame. Zero effort yields unavailable. Positive complete effort with no sightings yields zero observed encounters. Exclude inaccessible media from a claim of verified non-detection.

Pool using 100 × ΣE / ΣT for an effort-weighted network rate. The mean of station rates answers a different question, giving each eligible station equal weight. In the synthetic 30-minute previous-observation case, the four station rates average 150 versus the pooled 115.38 on 13 nights. Design-based inference to an entire landscape requires inclusion probabilities or defensible stratification.

## 2. Measure diversity at an explicit resolution

Use verified wild taxa at a consistent rank. Keep people, vehicles, livestock, blanks and unresolved records outside the wild species denominator, reporting their totals. Never count a genus-only record as another species if a member species is already present. Retain taxonomic concept IDs and recalculate both seasons under a common taxonomy.

| Metric | Calculation | Meaning and edge case |
| --- | --- | --- |
| Observed richness, q=0 | Count distinct eligible taxa with positive records | A minimum detected list. Complete empty samples yield zero. Unsampled units are unavailable. |
| Shannon entropy | H′ = −Σ pᵢ ln(pᵢ), omitting zero terms | Natural-log units. Here pᵢ is a taxon's fraction of verified taxon-events. |
| Hill q=1 | exp(H′) | Number of equally frequent taxa producing the same entropy |
| Hill q=2 | 1 / Σ pᵢ² | Inverse Simpson, weighted toward frequently recorded taxa |
| Gini–Simpson | 1 − Σ pᵢ² | Different scale from inverse Simpson. Always label the variant. |
| Pielou evenness | H′ / ln(S) | Undefined for fewer than two taxa |
| Incidence frequency | Eligible stations with a detection / eligible surveyed stations | Descriptive station use, subject to detection error |

With no records, suppress all proportion-based metrics. For one taxon, H′ is zero and q=1 and q=2 each give one. As a consistency check S ≥ exp(H′) ≥ inverse Simpson. When cameras yield repeated visits by the same animal, also compute a station-incidence profile, normalizing species incidence counts by their sum. Label the input and avoid mixing these weights with event proportions. See [vegan](https://vegandevs.github.io/vegan/reference/diversity.html) and [Hill-number rarefaction](https://doi.org/10.1890/13-0133.1).

### Effort, completeness and turnover

- **Alpha** summarizes within-unit diversity. **Gamma** uses the pooled community at the same resolution. A map of station richness needs matched effort, comparable coverage and a visible sample-size layer.
- **Beta** summarizes differences. With a shared taxa, b unique to the first list and c unique to the second, binary Jaccard dissimilarity is (b+c)/(a+b+c). Sørensen dissimilarity is (b+c)/(2a+b+c). Two empty lists are uninformative. For nonempty lists, the [Baselga partition](https://doi.org/10.1111/j.1466-8238.2009.00490.x) gives turnover min(b,c)/(a+min(b,c)) and nestedness-resultant dissimilarity as Sørensen minus turnover. The matched Rajasthan example gives 0.08 turnover and zero nestedness component. Detection failures can mimic replacement.
- **Accumulation** averages richness over sampling orders. Show chronological discovery separately because the field route affects it. Plot independent stations added and additional active time at fixed sites on separate axes. A flat curve can reflect a camera's limited view.
- **Coverage standardization** asks how much of the incidence probability mass the detected taxa represent, distinct from the fraction of all species already found. For repeatable station samples, construct a taxon-by-unit detection matrix at matched effort and include surveyed empty units. Supply the unit count with incidence frequencies. Inspect taxa recorded in only one or two units. Use [iNEXT](https://cran.r-project.org/web/packages/iNEXT/iNEXT.pdf) to compare q=0, 1, 2 at shared attainable coverage. Distinguish interpolation from extrapolation and show uncertainty. Do not extrapolate into unsupported habitats or treat correlated bursts as independent draws. See [Chao and Jost](https://doi.org/10.1890/11-1952.1).

## 3. Activity and seasonality

Use the first eligible timestamp per event. For each local clock hour split active intervals at bin boundaries and report encounters, operating hours and encounters per 100 operating hours. An unobserved hour is missing. For a normalized profile with full support, divide each hourly rate by the sum of the 24 rates. Publish total events and station contributions. Compare this pooled profile with equally weighted eligible station profiles to expose concentration.

Convert local seconds after midnight to θ = 2π × seconds / 86,400. Use circular smoothing so that 23:59 and 00:01 remain neighbours. Show raw observations and bandwidth sensitivity. For species A and B with normalized densities, overlap Δ is the integral of min(fA,fB) over a day. A simple binned alternative sums the smaller normalized share at each hour. Name which estimator was used. Use shared operating support. A kernel fitted to raw times can be biased by scheduled downtime.

The [overlap 0.3.9 manual](https://cran.r-project.org/web/packages/overlap/overlap.pdf) recommends Dhat1 for smaller samples and Dhat4 when the smaller sample has at least 50 observations. This is estimator guidance, not a guarantee of precision. Resample stations jointly across species and preserve contiguous time blocks where serial dependence matters. Sparse profiles should show observations and uncertainty without a confident peak. [Rowcliffe et al.](https://doi.org/10.1111/2041-210x.12278) require an additional assumption for percentage of time active, that all individuals are active at the daily peak. Avoid this claim for large predators without local support.

Define local season boundaries with field staff and recorded rainfall before comparison. Pair the same stations, habitat strata and years. Track IR mode, trail access, vegetation obstruction, camera replacement and service delays. Compare clock time with sunrise-relative time when appropriate, computing solar references privately. Preserve separate day and night exposure. Avoid attributing a difference to monsoon rainfall from one wet and one dry deployment.

## 4. Detection probability, trends and spatial inference

For a focal taxon construct repeated station histories such as **1, 0, NA, 0**. These mean verified detection, eligible surveyed non-detection, unavailable and eligible non-detection. Declare how partial occasions are handled. Check multiple occasion lengths against field ecology. A burst cannot supply independent repeat visits.

A single-season model uses latent site state zᵢ ~ Bernoulli(ψᵢ) and observation yᵢⱼ ~ Bernoulli(zᵢ pᵢⱼ). With constant conditional detection p = 0.2, five independent eligible occasions still miss an occupied site with probability 0.8⁵ = 32.8%. This illustrative calculation assumes closure and no false positives. Assess habitat and landscape covariates for ψ and effort, placement, season, vegetation and device for p. [unmarked](https://cran.r-project.org/web/packages/unmarked/unmarked.pdf) documents the model. Verify rare records or use a validated misclassification model. With wide-ranging elephants or tigers, report use of the sampling unit over the window if permanent occupancy is untenable.

For trends, consider repeated-site count models with log(active nights) as an offset, station effects and explicit season, year and hardware terms. Exclude zero effort. Check excess variation, zeros, residual spatial structure, confounding and proportionality to effort. Contrast paired changes with all-site estimates. Multi-season occupancy needs repeated occasions within stable periods and interpretable transitions between periods. Label results as encounter trends or site use. Density estimation requires a separately justified design.

Map unsampled, uncertain, sampled zero and positive stations separately. Restrict exact coordinates. For public products aggregate or suppress sparse cells under an approved disclosure rule and remove sensitive metadata. A dense cluster of points can indicate camera placement. Compare matched effort, neighbouring grid sizes and withheld sites before interpreting spatial patterns. Test movement hypotheses with independent field evidence before naming a corridor.

## 5. Validation before release

- Reconcile deployment logs and card inventories with local officers. Reproduce one manually checked season. Compare every station count against the survey's original encounter definition. Explain differences before release.
- Verify exact-gap ties, duplicate media, midnight crossings, clock changes, overlapping outages, paired views, no effort, one taxon, mixed bursts, unknown labels and delayed corrections. Confirm imported archives cannot trigger alerts.
- Resample independent stations within design strata, preserving both seasons and all observations of each selected station. Use spatial blocks if nearby stations share movements. Report confidence intervals, sample counts and leave-one-station-out changes. For too few independent units, publish individual summaries and mark inference unresolved.
- Audit a probability sample of predicted blanks, common classes and unknowns in addition to all unusual records. Use inclusion weights if estimating error from unequal sampling. Recompute the encounter table after adjudication. A corrected record can bridge two events, so simply decrementing a counter is unsafe.
- Record survey ID, data snapshot, taxonomy, model and review versions, local time basis, effort mask, encounter rule, filters, uncertainty method and privacy policy with each export. Link [Camtrap DP](https://camtrap-dp.tdwg.org/data/) deployment and observation identifiers to a separate outage ledger and analysis manifest. Rebuild affected summaries after changes. Suppress comparative rankings when reasonable alternatives change the conclusion.

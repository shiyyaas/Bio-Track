# Phase 6 · Kerala identification trial

[Findings](phase-6-identification.md) · [Methods](phase-6-methods.md) · [Data permissions](phase-3-acquisition.md) · [Detection benchmark](phase-5-benchmark.md) · [Warning pilot](phase-2-pilot.md)

**Proposed experiment.** No Kerala predictions, alert performance or deployment thresholds have been measured. Decide separately which taxa can be suggested, which require specialist review and whether any can eventually be accepted automatically.

## 1. Establish reference data

Obtain authorized, consecutive triggers from contrasting landscapes, camera makes and seasons. Seek forest interior and fringe sites, evergreen forest, deciduous forest and high-elevation grassland. Record day colour, twilight, infrared, rain, motion blur, occlusion, visible crop area, age class if defensible, and multiple-animal presence. Include blanks, livestock, domestic animals, human co-occurrence and corrupt inputs. Protect people and locations. Treat web photographs as a separate training experiment. The [Phase 3 inventory](phase-3-datasets.md) found no explicit machine observations in its Kerala still-image query.

Keep paired cameras, near duplicates, full bursts and repeated views of a passage together. Assign entire sites to training, model selection, calibration and locked test partitions. Reserve a later deployment for drift. If scarce data require rotating site folds, report exploratory results and collect an independent confirmation set. Document possible overlap with public pretraining. Use a separate enriched error set for rare animals and difficult light. Estimate natural workload only from consecutive triggers or properly weighted samples.

Two local reviewers independently label each visible animal and the set of species per trigger without model suggestions. Preserve unresolved examples. Have a specialist adjudicate conflicts and rare records. Record diagnostic evidence, finest justified rank, visibility and agreement. Include distractors beyond the project list. Freeze a versioned concept ID, scientific name, authority, aliases and approved English and Malayalam names. Require an expert to confirm translations and changes in taxonomic scope. Never silently merge historical labels after a split.

## 2. Compare methods on the same evidence

| Question | Comparison | Failure to count |
| --- | --- | --- |
| Can it name a visible animal? | Expert boxes versus Phase 5 boxes and whole images | No box, truncated animal, mislocalized crop, incorrect name |
| Does a regional model help? | SpeciesNet crop and whole-frame variants versus IND-ADS-v1 on confirmed common labels | Additional misses on the full 20-target set, including absent classes |
| Can sparse local examples help? | Zero-shot prompts, then 1, 5 and 20 independent examples per class where available, with repeated training draws | Sensitivity to the examples, unsupported species and extra reviewer time |
| Can an unfamiliar animal be rejected? | Hold out whole taxa from local fitting and prompt candidates. Separately include taxa absent from the model vocabulary | Confident assignment to a known class. A locally withheld taxon may still have appeared in pretraining |
| Does geography help? | Raw scores, country-only processing, missing location and intentionally incorrect metadata on identical images | Correct answers suppressed, implausible answers corrected and rank changes |
| Does temporal fusion help? | Single frame, highest score, quality-selected crop and track-level average | Minority species lost, identity swaps and delays to first useful evidence |

Freeze candidate names, prompts and preprocessing before opening the test set. Include nearby look-alikes and unrelated animals. A forced choice among the 20 project names is unsuitable for new species discovery. Compare an independent encoder and a locally fitted head before full fine-tuning. Track total expert minutes, storage, device throughput and energy per reviewed trigger. Keep the detector fixed for classifier comparisons, then repeat with the complete pipeline.

## 3. Decide when to abstain

1. Separate read failure, likely blank, visible but unidentifiable animal, suspected unrepresented species, higher taxon and species-level prediction. Only a reviewer can confirm a novel record during this pilot.
2. Fit temperature scaling on held-out logits if available. Compare against uncalibrated scores using reliability plots, negative log likelihood and multiclass Brier score. Evaluate infrared and daylight separately. A calibrated closed-set probability can still be high on an unseen species.
3. Compare maximum class probability, the gap between the top two candidates and distance to known training examples as rejection signals. Tune on different unknown taxa from those used for final testing. Reject contradictory sequence evidence. Use a genus or family prediction only when that rank has independently met its validation criterion.
4. Set minimum precision, recall and maximum false acceptance with researchers and response teams before testing. Choose per-taxon thresholds on calibration sites to maximize coverage subject to those limits. Retain human review for sparse groups. Never use a single model score as authorization to send an alert.

### Score the cost of uncertainty

| Measure | Denominator and interpretation |
| --- | --- |
| Per-taxon precision and recall | Correct species calls / all calls for that species, and recovered true instances / all reference instances. Include abstentions and detector misses in end-to-end recall. |
| Macro F1 and top-three recall | Average per-species F1 with a declared supported set and sample counts. Report the fraction of identifiable cases with the truth among three suggestions separately. |
| Coverage and selective risk | Accepted predictions / eligible cases and wrong accepted predictions / accepted predictions. Plot risk as coverage increases. Report undefined ratios explicitly. |
| Unknown false acceptance | Out-of-vocabulary animals assigned a known species / all reference out-of-vocabulary animals. Report poor visibility separately. |
| Mixed-trigger recovery | Compare predicted and true species sets per trigger. Report exact-set accuracy and missed secondary species. Do not label every animal from the dominant track. |
| Operational value | Minutes per 1,000 triggers, corrections, missed priority cases, and time to first useful evidence. Compare blinded manual review with assisted review on balanced assignments. |

**Illustration.** Of 100 expert-confirmed leopard triggers, 80 reach the classifier and 72 are named correctly. Conditional recall is 72/80 = 90%. End-to-end recall is 72/100 = 72%. If another eight non-leopard triggers are called leopard, precision is 72/80 = 90%. Report all three alongside the confusion matrix, including the unknown column.

Resample whole sites for paired 95% intervals. Show individual site results when clusters are scarce. Inspect high-confidence errors, disagreements and a random sample of both accepted and rejected cases. Use known sampling probabilities to correct verification bias. Compare verified and proposed species lists for spurious additions and omissions. No encounter rate is estimated in this trial.

## 4. Preserve decisions and protect response operations

Keep an immutable chain from media and crop IDs to detector version, track, classifier hash, vocabulary, raw top candidates, score kind, calibration version, location rule, processed rank and decision. Store each review as a new revision with time and reason. Return adjudicated corrections only to a future training partition. Hold the locked test set outside active learning.

For [Camtrap DP](https://camtrap-dp.tdwg.org/data/#observations), export the latest defensible scientificName, classificationMethod (human or machine) and classificationTimestamp when known. Use classificationProbability only when meaningful for the latest decision. Omit it after human correction unless that reviewer supplied a probability. Retain raw model scores internally. Do not fabricate a species for unresolved observations. Check the target schema and restrictions on sensitive metadata before release.

A fresh, plausible high-risk sighting can enter restricted human review before species confirmation. Preserve the original evidence if geographic filtering changes a candidate. Suppress stale or imported events, use test recipients and deduplicate updates to one incident. Keep survey verification separate from incident handling.

Promote a taxon only when its locked-test bounds meet agreed limits across relevant conditions and reviewer burden is sustainable. Audit a fresh sample after camera, season, checkpoint or taxonomy changes. Revert affected taxa to manual review if errors increase or a label disappears. Individual re-identification remains outside this study.

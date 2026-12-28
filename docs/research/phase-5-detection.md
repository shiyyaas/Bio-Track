# Phase 5 · Wildlife detection and tracking for BioTrack

**Decision** — Benchmark MegaDetector v5a and v1000 Redwood on the same local triggers. Add Cedar as a smaller candidate. For short photo bursts, start with the maximum visible count and preserve the supporting frame. For continuous video, test ByteTrack against a simple motion baseline and BoT-SORT. Keep uncertain observations available for review. No Kerala release threshold or production stack has been selected.

[Evidence and reanalysis](phase-5-methods.md) · [Field benchmark](phase-5-benchmark.md) · [Sources with pinned code](assets/phase-5/sources.csv)

## 1. Treat the capture modes differently

| Input | Decision and output | What would make it unreliable? |
| --- | --- | --- |
| Single still | Locate animals, people and vehicles. Show the visible boxes and unresolved regions. | Cropping, a small bird at the margin or a hidden calf can make a visible count incomplete. |
| Short trigger burst | Keep every frame together. Use the highest animal score for review priority. Compute maximum simultaneous visible animals for the count baseline. | A second animal arriving after the first leaves may never share a frame. A false box may inflate the maximum. |
| Continuous clip | Associate detections within a clip using timestamps. Store both the peak visible count and candidate trajectories. | Overlap, abrupt cuts, low sampling rate, re-entry or camera movement can merge or split tracks. |
| Paired stations or repeat triggers | Apply the survey's matching and encounter rules after review. Record the exact interval and its reference timestamp. | Two views may show one passage. A local tracker ID has no meaning on another device. |
| Connected warning | Start a restricted review when evidence warrants it. Update the same incident with later frames. | Waiting for a whole clip can consume the available warning time. Stale uploads can create false emergencies. |

**Example.** Three elephants pass behind a tree. Frames show 2, 3, 1 and 2 animals. The frame sum is eight. The peak is three. A tracker might produce four IDs if one elephant reappears under a new ID. Preserve the frame supporting three, mark the uncertain join and request review. If the same trigger qualifies as one independent encounter, its survey numerator is one. These quantities should have separate fields on the dashboard.

## 2. What we measured from public detector outputs

We reanalysed [LILA's published predictions](https://lila.science/megadetector-results-for-camera-trap-datasets/) for the WCS animals partition. For each of **1,207,338 matched image paths**, we took the maximum animal score. We then took the maximum over each of **166,258 inferred location–sequence pairs**. A sequence enters the priority queue when any animal score reaches the threshold.

| Threshold | Selected by v5a | Selected by v5b | Only v5a | Only v5b | Different decisions |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 0.10 | 105,133 | 104,210 | 6,369 | 5,446 | 11,815 |
| 0.20 | 98,953 | 98,114 | 4,371 | 3,532 | 7,903 |
| 0.40 | 93,716 | 93,149 | 2,384 | 1,817 | 4,201 |
| 0.70 | 88,265 | 87,956 | 1,452 | 1,143 | 2,595 |
| 0.90 | 74,812 | 74,192 | 2,766 | 2,146 | 4,912 |

![Sequences selected by only one of two detector versions at eight thresholds](assets/phase-5/routing.svg)

[Image and sequence tables](assets/phase-5/routing.csv) · [Reproduction script](assets/phase-5/audit.py)

At 0.20 the queues differ in size by just 839, yet **7,903 sequences change sides**. Reviewing either model's selections would include 102,485 sequences. It would add 3,532 to the v5a queue and still leave 63,773 selected by neither. During a model upgrade, inspect disagreements and randomly audit the jointly negative group. A consensus-only review cannot find shared misses.

Raising v5a from 0.20 to 0.40 removes 5,237 sequences from priority review. The analysis cannot tell how many contain wildlife or how long review would take. The source warns of training overlap and truncated scores. Phase 3 found no Indian country code in this WCS release. These are routing statistics on published outputs. No detector was trained or run here.

## 3. Detector shortlist

The [MegaDetector release notes](https://github.com/agentmorris/MegaDetector/blob/993a001bb40cf7b51bd77a0fe5e3abbdb70ddbb7/docs/release-notes/mdv1000-release.md) report animal average precision across IoU thresholds 0.50–0.95 normalized to v5a. The numbers below are ratios on the maintainer's evaluation, with no direct conversion to Kerala recall or percentage accuracy.

| Model | Architecture | Input side | Relative animal AP | Nominal billion operations |
| --- | --- | ---: | ---: | ---: |
| v1000 Redwood | YOLOv5x6 | 1280 | 1.009 | 209.8 |
| v5a | YOLOv5x6 | 1280 | 1.000 | 209.8 |
| v1000 Cedar | YOLOv9c | 640 | 0.991 | 102.1 |
| v5b | YOLOv5x6 | 1280 | 0.986 | 209.8 |
| v1000 Larch | YOLO11L | 640 | 0.969 | 86.9 |
| v1000 Sorrel | YOLO11s | 960 | 0.967 | about 30 |
| v1000 Spruce | YOLOv5s | 640 | 0.864 | 16.5 |

[Machine-readable comparison](assets/phase-5/detectors.csv). The source extrapolates Sorrel's compute figure. Hardware and runtime determine actual latency.

- **Reference pair.** Redwood's reported ratio is 0.9% higher than v5a, with the same nominal compute. Compare paired misses among small animals and night triggers. The author cautions against transferring a v5 threshold unchanged to v1000. Tune each on validation sites at a common target recall.
- **Compute-constrained candidates.** Cedar uses about half the nominal operations of Redwood. Test whether the smaller input loses distant animals. If device tests demand more savings, evaluate Sorrel and Spruce. A lower aggregate AP can still be acceptable for a specific task if local miss limits are met.
- **Custom YOLO.** YOLOv8n provides a reference for the elephant study below. YOLO11n and YOLO26n offer compact comparisons. Evaluate a pretrained camera-trap model before funding local fine-tuning. Generic object taxonomies leave many Western Ghats taxa uncovered. Compare the same broad animal/person/vehicle targets and document unsupported categories. Measure duplicate boxes when testing end-to-end versus suppression-based heads.
- **Transformer comparison.** RT-DETR-R18 and RT-DETRv2-S provide a different detection architecture. The official table reports 46.5 and 48.1 COCO AP respectively at 640 with 217 FPS on a T4 using TensorRT FP16. These numbers cannot be compared directly with normalized MegaDetector AP or field-device throughput. Test one compact variant only after aligning data, class mapping, precision and hardware.
- **Small animals and unfamiliar taxa.** Test a full frame plus overlapping tiles on a dedicated small-target subset. Translate boxes to original coordinates, merge duplicate tile-edge detections and audit adjacent animals that get merged. SAHI provides a reference implementation. Grounding DINO can propose boxes for expert labelling and BioCLIP can rank crop hypotheses. Neither proposal is a verified label. Keep open-vocabulary experiments separate from live alerts.

The [Phase 4 catalogue finding](phase-4-competitors.md) makes the Central India classifier and SpeciesNet useful downstream comparators. An animal missed by a crop-based detector never reaches the classifier. Report classification performance conditional on a valid crop and separately across all expert-confirmed encounters.

## 4. Difficult conditions in Kerala

The [Kerala-focused elephant paper](https://doi.org/10.70102/afts.2026.1837.148) used 436 held-out images, including 130 elephant-positive images with 230 boxes. The source animals were **African elephants**, mostly in daylight. The authors simulated darkness and vegetation over about 35% of boxes. Table 2 supports a more specific comparison than the headline model result.

| Method under combined darkness and occlusion | Recall | Negative images with a detection |
| --- | ---: | ---: |
| YOLOv8n baseline | 0.452 | 0.431 |
| Degradation-aware training only | 0.630 | 0.474 |
| Full proposed model | 0.609 | 0.431 |
| Full model with enhancement | 0.365 | 0.366 |

Enhancement reduced the reported false-alarm fraction by 0.065 while lowering recall by 0.244 versus the full model without enhancement. Treat enhancement as a separate experiment. The paper also used synthetic 12-frame sequences, one training seed and unequal training durations. No Asian elephant, monsoon, infrared or real-video performance follows from this comparison.

| Failure to test | Proposed comparison | Keep visible in the results |
| --- | --- | --- |
| IR bloom, motion blur, reflective eyes | Raw versus enhanced, with camera mode confirmed by metadata or operator | Recall by distance, day/IR and species group |
| Rain, mist, droplets, moving foliage | Single frame versus burst context and motion cues | False priority triggers and missed stationary animals under documented weather |
| Persistent branch, strap or timestamp overlay | Review recurrent boxes at a fixed station | Misses near roosts, resting sites and regular crossings before any suppression |
| Small birds, civets and partial animals | Default resolution versus larger input or tiling | Object size in pixels, edge truncation and adjacent-box merges |
| Overlapping adults and calves | Vary duplicate suppression using identical raw proposals | Under-counted groups, false splits and calf recall |
| Person with an animal | Preserve both classifications and inspect redaction | Privacy misses in original derivatives, exports and alert previews |

Wang et al. (Q00) studied optical flow and median-based temporal context. Zhang et al. (Q01) explored empty-frame filtering with context. Motion alone cannot distinguish swaying leaves from wildlife. A motionless animal can disappear into a background estimate. The [day/night classification study](https://doi.org/10.1111/2041-210x.70132) also shows why downstream occupancy analyses need precision and uncertainty checks.

## 5. When tracking improves the answer

![Private iWildCam counting error for eight configurations using Redwood detections](assets/phase-5/burst-counts.svg)

[Source values](assets/phase-5/burst-counts.csv) · [Cunha et al., PuTR-CouT preprint, Table 1](https://arxiv.org/pdf/2609.05038)

The iWildCam 2021 comparison concerns short sequences of one to ten frames, often around one frame per second. The metric averages per-species root mean squared count error. It mixes identification and counting error. In the private results, improved MaxBoxCount scored 0.0238785, PuTR-CouT with Swin-B 0.0248642, BoT-SORT with MegaDescriptor 0.0272918 and ByteTrack with sequence classification 0.0282785. Lower is better. The public split instead favored PuTR-CouT with MegaDescriptor over MaxBoxCount. A single winning configuration is not established.

The improved box baseline assigns one species to the sequence. This is a real limitation for mixed groups. Preserve the simple baseline and also evaluate a per-species peak with verified labels. Do not call the latter a reproduction of the paper. A tracker adds value if it resolves sequential arrivals, allows track-level verification or improves count accuracy under local conditions.

### Continuous video candidates

| Method | Mechanism | Decision test |
| --- | --- | --- |
| IoU or SORT baseline | Link overlapping boxes, optionally predict motion with a Kalman filter | Establish how much continuity a fixed camera already provides. |
| ByteTrack | First match strong detections, then use weaker boxes to recover eligible tracks | Check partial occlusion against false continuations into vegetation. |
| BoT-SORT | Motion, optional appearance features and camera-motion compensation | Test compensation off and on for stable and shaking cameras. Add appearance only if it reduces swaps without matching look-alike individuals. |
| OC-SORT | Uses observations to improve motion estimates around missed detections | Compare abrupt turns and reappearance. Long gaps remain ambiguous. |
| PuTR-CouT | Learned association designed for sparse bursts, with synthetic training sequences | Research candidate if mixed-species or sequential arrival errors persist. Requires separate validation and implementation review. |

In [AnimalTrack Table 4](https://arxiv.org/pdf/2205.00158), SORT had HOTA 42.8 and IDF1 49.2, while ByteTrack had HOTA 40.1 and IDF1 51.2. The ranking changes with the metric. The ten categories included deer, pigs and zebras but no elephants or tigers. The comparison cannot choose a Kerala tracker. Evaluate HOTA, identity switches, fragmentation and count error together.

### Three implementation checks before any field trial

1. **Preserve the second association stage.** In the inspected Ultralytics ByteTrack implementation, boxes above 0.10 and below 0.25 enter the low-score pool under the supplied defaults. An upstream filter at 0.25 discards that pool. Keep detection retention, track creation, review priority and alert authorization separate.
2. **Measure time in seconds.** Original ByteTrack scales its buffer by frame rate. The inspected Ultralytics class uses the configured frame count directly. Thirty processed frames span roughly one second at 30 updates/s and 30 seconds at one update/s. Test dropped frames and variable timing. Reset state across unrelated triggers, camera changes, cuts and clock resets.
3. **Inspect what is enabled.** The reviewed Ultralytics BoT-SORT configuration uses sparse optical flow and disables appearance ReID by default. Record the actual settings. Within-clip appearance association does not establish a persistent animal identity.

See the [benchmark protocol](phase-5-benchmark.md) for field splits, thresholds, hardware and acceptance tests. The [methods log](phase-5-methods.md) distinguishes published evidence, code inspection, our workload analysis and decisions still awaiting data.

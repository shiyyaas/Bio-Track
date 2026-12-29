# Phase 6 · Species classification and identification for BioTrack

**Decision** — Start with assisted identification. Compare SpeciesNet crops with the Central India classifier on shared taxa. Build an expert review set first for the species neither can name. Keep the two hornbills, lion-tailed macaque and Nilgiri tahr on the priority list even when the installed classifier lacks a label. A model upgrade must pass a taxon-by-taxon check before it changes what appears in survey reports.

[Evidence and reproduction](phase-6-methods.md) · [Kerala trial](phase-6-trial.md) · [Source register](assets/phase-6/sources.csv) · [Target species audit](phase-3-species-audit.md)

## Which targets can the models name?

We checked the 20 [Phase 3 targets](assets/phase-3/coverage.csv) against two Google SpeciesNet label packages, their India rules, the published migration map and the 40 labels in AddaxAI's Central India catalogue. This is a **metadata audit**. We did not run inference or measure Kerala accuracy.

![Comparison of 20 Kerala targets across two SpeciesNet label files and the Central India catalogue](assets/phase-6/coverage.svg)

[Underlying crosswalk and split counts](assets/phase-6/coverage.csv). Each green cell means an exact genus and species match explicitly listed for India. Blue indicates a plausible regional common name requiring confirmation. Amber means broader than the target. Grey means no match under the audit rules. The 20 rows are a project selection, not an inventory of Kerala.

- **Twelve shared species names.** Both SpeciesNet files contain Asian elephant, tiger, leopard, wild boar, small Indian civet, leopard cat, brown palm civet, gaur, dhole, sloth bear, sambar and chital. Each file matches 13 of 20 overall. Every exact match passed the country-only IND check. A country rule says nothing about local occurrence or whether an image is identifiable.
- **One gain and one loss.** Nilgiri tahr appears in the 4.1 label file. Indian giant squirrel appears in 4.0 and the official conversion maps it to genus *Ratufa*. A converted 4.0 output cannot acquire tahr recognition from that table. Preserve original classifications when migrating records. Verify the installed checkpoint's output order and actual supported labels before claiming either species.
- **Six persistent gaps.** Lion-tailed macaque, Malabar grey hornbill, great hornbill, stripe-necked mongoose, Nilgiri marten and Nilgiri langur lack exact matches in both lists. Central India offers no species-specific candidate for these six. Its broad birds and langur labels can route review. Bonnet or rhesus macaque predictions require particular scrutiny where a lion-tailed macaque is plausible.
- **Central India adds a regional comparison.** Ten common names are plausible matches, four target rows have only broader labels and six lack matches. All ten candidates also occur in both global lists. Even a perfect selector between these sources would leave the six shared gaps under this crosswalk. No accuracy ceiling follows from the unweighted fraction of target names.

### What the model card reveals

The [Google 4.0.1a model card](https://github.com/google/cameratrapai/blob/3688c34a89db911fa9f43251b62811da8d3991c3/model_cards/v4.0.1a.md) lists 44,226,738 training images and 32,882 training locations. Its country tables list 76,050 training and 3,820 validation images under IND. No IND row appears in the test table, which includes unknown countries. The card provides separate country and taxon counts. We cannot infer the number of Indian tiger images or identify a Kerala holdout from those margins.

| Exact card label | Training images worldwide | Test images worldwide |
| --- | ---: | ---: |
| Wild boar | 645,796 | 14,311 |
| Asian elephant | 8,218 | 791 |
| Leopard | 5,019 | 52 |
| Tiger | 815 | 165 |
| Brown palm civet | 144 | Unlisted |
| Sloth bear | 23 | Unlisted |
| Indian giant squirrel | 1 | Unlisted |

Image counts can include many similar frames. A missing row is left unknown. Even an exact label with thousands of examples requires local testing. The [repository overview](https://github.com/google/cameratrapai/tree/3688c34a89db911fa9f43251b62811da8d3991c3) describes a larger training corpus and links 4.0.3a and 4.0.3b. The older card's counts belong only to its named version.

The [AddaxAI catalogue](https://docs.addaxai.com/docs/reference/model-zoo#IND-ADS-v1) describes IND-ADS-v1 as a SpeciesNet adaptation for Central Indian dry and moist deciduous forests, with 1.1 million examples from 10,300 locations. It attributes about 70% to Wildlife Conservation Trust and 30% to LILA. Shared public data make agreement between these models weak evidence of correctness. The catalogue links CC BY-NC 4.0. Confirm intended use and attribution with the owner before integrating weights. The catalogue does not establish performance on Western Ghats evergreen forest, high-elevation grassland or monsoon IR.

## How should BioTrack identify an animal?

### 1. Keep location, crop and sequence effects separate

[Gadot et al.](https://doi.org/10.1049/cvi2.12318) report around 25% improvement in macro F1 with detector crops on a large long-tailed dataset. This is the authors' relative wording. A crop removes distracting background, but a missed box also removes the classifier's opportunity to recognize the animal.

[Beery et al., Table 1](https://arxiv.org/pdf/1807.04975) give a useful breakdown for Caltech Camera Traps-20, a 20-location, 15-class subset with empty images excluded from these classification experiments. Lower top-1 error is better.

| Input and decision | Familiar locations | New locations |
| --- | ---: | ---: |
| Whole image | 19.06% | 41.04% |
| Annotated box | 8.14% | 19.56% |
| Most confident image in sequence | 17.70% | 34.53% |
| Most confident box in sequence | 7.06% | 15.77% |

[Table data](assets/phase-6/location.csv). The box advantage at new locations is 21.48 percentage points for single inputs. With boxes, the most-confident sequence result is a further 3.79 points lower, with a different decision unit. The paper's oracle assumes access to correctness and is excluded. Real detector boxes and mixed-species bursts require new tests.

[WILDS](https://arxiv.org/pdf/2012.07421) also reports iWildCam2020 macro F1 falling from 47.0 at familiar locations to 31.0 at held-out locations. Species composition changes with location. Keep a common-species comparison alongside the full new-site result so that missing classes remain visible.

**BioTrack proposal.** Pass each [Phase 5](phase-5-detection.md) box with its original frame, timestamp and optional clip-local track. Compare a tight crop, padded crop and whole image. For continuous video, combine evidence only within reviewed or defensible tracks. Compare best-quality frame, highest confidence and mean class scores over separated frames. Retain disagreement. Adjacent frames share errors, so multiplying their probabilities can turn one mistake into artificial certainty.

### 2. Test local specialization where it can help

[DeepFaune New England, appendix](https://doi.org/10.1002/ece3.72174) compared a regional DINOv2-based classifier with SpeciesNet on the same validation crops and a restricted 24-label task including a no-species class. The authors report 97% versus 90% accuracy. Locations were separated and rare taxa with fewer than 3,000 candidate samples were excluded. Architecture, computational cost and possible training overlap also differed. This is evidence to run a matched regional trial. It gives no expected Kerala improvement.

Start with frozen features and a small supervised classifier before fine-tuning a backbone. Compare BioCLIP 2, a general visual encoder such as DINOv2 and a supervised ConvNeXt baseline on identical examples. Lock image resolution, label definitions, sampling budget and sites. Test class-balanced sampling against natural frequencies and recalibrate on representative triggers. The [BioCLIP 2 paper](https://proceedings.neurips.cc/paper_files/paper/2025/file/94da80cbfe870c1db958c88a8a27018c-Paper-Conference.pdf) provides a reason to include several annotation budgets.

![Published BioCLIP 2 zero, one and five shot accuracy on five camera-trap datasets](assets/phase-6/transfer.svg)

[Table 7 values](assets/phase-6/transfer.csv). Across five datasets the reported means were **53.8% zero-shot, 48.1% one-shot and 67.7% five-shot**. One-shot fell below zero-shot in four datasets. Five-shot improved on zero-shot in all five. These are different classification protocols. Five adjacent pictures of one animal do not establish transfer across cameras. The [benchmark card](https://huggingface.co/datasets/imageomics/IDLE-OO-Camera-Traps) describes 2,586 images and mixed ranks for Island. No Kerala IR breakdown is established. Use text prompts and retrieved examples as suggestions for reviewers, with explicit rejection available.

### 3. Separate species, uncertainty and action

A poor image of a known species, a clear animal outside the label set, a failed crop and a verified blank need different outcomes. Let experts choose the narrowest defensible rank. A family-level identification can support a family query while remaining absent from verified species richness.

| Kerala review case | Evidence to inspect | Safe outcome when evidence runs out |
| --- | --- | --- |
| Brown palm versus small Indian civet | Full body, tail pattern, exposure and adjacent frames. Both can be active at similar times in [Nelliampathy](https://doi.org/10.11609/jott.7012.13.11.19466-19474). | Retain civet-level evidence when justified. Never use time alone to choose species. |
| Stripe-necked mongoose versus other mongooses | Neck and flank views, blur, daylight and IR. Include ruddy and Indian grey mongoose distractors. | Route to a specialist even if the classifier confidently names an available alternative. |
| Leopard, leopard cat and domestic cat | Body proportions, multiple views and scale evidence. A cropped spot pattern can be ambiguous. | Keep unresolved felid and flag a credible live hazard separately. |
| Lion-tailed macaque, bonnet macaque and langurs | Face, mane, tail and missing body parts across frames. | Retain defensible primate rank. Do not convert langur to Nilgiri langur by geography. |
| Hornbills and other birds | Bill, casque, plumage, distance, silhouettes and canopy coverage. | Preserve bird or family rank. Ground-camera absence cannot establish canopy absence. |
| Gaur versus cattle, wild pig versus domestic pig | Herd context and expert assessment of domestic status. | Keep domestic status separate from the taxon. Resolve the Phase 3 gaur name conflict before merging records. |

The [Phase 1 study lists](assets/phase-1/species.csv) reported stripe-necked mongoose in all five selected sources and Nilgiri marten in four. Neither has an exact label here. This makes them practical tests for false assignment to familiar species, irrespective of apparent model confidence. The lists measure mentions, with no inference about encounter frequency.

**Example.** A burst shows a clearly identifiable sambar beside a partially visible small carnivore. Save two observations with separate evidence. A reviewer can accept sambar and leave the carnivore unresolved. A later identification revises the second observation, retaining its original evidence and history. Neither a track ID nor a species name establishes individual identity across cameras.

[Proceed to the trial design](phase-6-trial.md) for review rules, open-set testing, export semantics and decision criteria.

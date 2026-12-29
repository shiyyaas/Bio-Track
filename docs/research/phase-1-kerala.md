# Phase 1 · Camera trapping and wildlife conservation in Kerala

[Baseline protocol](01-baseline.md) · [Field companion](phase-1-field.md) · [Search log](phase-1-methods.md) · [Evidence](EVIDENCE.md)

**Decision** — Start with a traceable survey workflow. A reviewer should be able to open a number on a chart, see the encounters behind it, inspect the original files and recover the camera placement, downtime and counting rules. Test conflict warnings separately with simulated recipients.

This is a desk study. The [baseline protocol](01-baseline.md) still requires field observations. Source IDs below resolve to the [bibliography with DOI links and review depth](assets/phase-1/sources.csv). The [research log](phase-1-methods.md) describes selection, uncertainty and reuse.

## What Kerala studies actually measured

| Landscape and source | What the researchers reported | What BioTrack should preserve |
| --- | --- | --- |
| [Wayanad Wildlife Sanctuary, w0](https://doi.org/10.11609/jott.3651.10.1.11218-11225) | November 2016 through February 2017, 111 camera locations, 25 mammal species including nine small carnivores. Civets were nocturnal and mongooses diurnal in this sample. | Capture time, clock corrections and camera mode. A four-month survey cannot describe year-round activity. Location count alone gives no active effort. |
| [Silent Valley National Park, 30](https://doi.org/10.11609/jott.2992.10.8.12091-12097) | September 2015 through April 2016. Seven small carnivores. The authors report 44% for small Indian civet and 1% for Nilgiri marten. | Audit low-frequency detections. These are reported study shares. The abstract alone cannot establish a population ratio or a classifier training distribution. |
| [Eravikulam National Park, s4](https://doi.org/10.11609/jott.2211.9.11.10880-10885) | Nine small carnivores in montane forest. Jungle cat led the records, followed by leopard cat and stripe-necked mongoose. | Validate separately in montane settings. A review queue tuned to Wayanad's most frequent species may miss local priorities. |
| [Nelliampathy Reserve Forest, 32](https://doi.org/10.11609/jott.7012.13.11.19466-19474) | Six species. Activity overlap was greatest between brown palm and small Indian civets, lowest between stripe-necked mongoose and small Indian civet. | Keep a record per species in mixed encounters. Compare timing with sample sizes and uncertainty. Temporal overlap alone cannot demonstrate competition. |
| [Parambikulam Tiger Reserve, t5](https://doi.org/10.11609/jott.2311.8.11.9306-9315) | Eleven small carnivores reported across a study with 1,350 trap nights, 242 km of day transects and 344 km of night spotlight transects. | Tag observation method. Do not divide a combined species list by camera effort. The approximately 90% figure here concerns civets among small carnivore captures, unrelated to blank triggers. |

![Study reporting matrix for 12 small carnivores across five Kerala landscapes](assets/phase-1/species.svg)

**How to read the figure.** [Underlying records](assets/phase-1/species.csv) use one cell per taxon and study. The five lists contain 42 mentions of 12 distinct taxa. Small Indian civet, stripe-necked mongoose and leopard cat occur in all five. The first four lists alone share those same three. This is a comparison of reporting across selected publications. It cannot estimate occurrence probability, rank reserves or validate AI coverage.

**Practical use.** Include those three taxa in a cross-site review exercise if permitted images exist. Add visually similar civets and mongooses, partial views, small animals near the frame edge, and an explicit unknown option. Include a separate rare-species set for Nilgiri marten. Check a sample of predicted blanks independently. Keep deliberately enriched test sets out of prevalence estimates.

## Conservation questions change the survey

**Occurrence and connectivity.** [Raman and colleagues, g4](https://doi.org/10.11609/jott.2347.8.11.9367-9370) reported brown mongoose records in protected areas including Periyar and at a tea plantation in Idukki. This supports recording land use outside protected areas. Neither a line between sightings nor a suitable habitat patch proves an animal travelled between them. The [Periyar overlap paper](https://doi.org/10.2478/s11756-020-00645-1) was located but its methods were unavailable. No Periyar detection rate is inferred.

**Scavenger conservation.** [Vishnu and colleagues, 314](https://doi.org/10.1111/btp.13377) studied dog and vulture visits to carcasses in Wayanad. Carcass size mattered for the overlap they observed. Record carcass presence, size category and time available. A camera deliberately watching a carcass samples visitation under that condition. Exclude these deployments from general trail comparisons unless explicitly stratified. A dog label has ecological value here.

**Endemic species and canopy gaps.** [Shameer and colleagues, b2](https://doi.org/10.1080/24749508.2021.1971411) report nocturnal activity and coat variation in brown palm civets across the Western Ghats. Retain difficult colour variants for expert review. Ground-facing cameras can only observe the part of an animal's activity within view. Before claiming coverage of hornbills or lion-tailed macaques, compare ground records with a separately documented canopy or observer survey. The reviewed small-carnivore studies cannot validate bird performance.

**Tigers and population claims.** India's [2022 assessment release](https://www.pib.gov.in/PressReleasePage.aspx?PRID=1943922) distinguishes 3,080 unique tiger sightings from a national average estimate of 3,682 after analysis including areas without camera trapping. It also reports localized Western Ghats declines. Neither figure is a Kerala count. In a [Western Ghats leopard cat study, w6](https://doi.org/10.1093/jmammal/gyv079), 16,736 camera-days yielded 65 detections of 43 identified individuals. Researchers used spatial capture–recapture to estimate density. BioTrack should display frames, tracks, independent encounters and verified identities separately. A track that ends when an animal leaves a video cannot establish a new individual on its return.

**Human–elephant coexistence.** [Morrison and colleagues, c3](https://doi.org/10.1016/j.gecco.2025.e03742) analysed 1,942 incidents drawn from compensation records in Wayanad for 2011–2023 and found seasonal variation in predicted risk. Compensation data depend on reporting and eligibility. A camera detection records presence, a claim records a reported impact, and a warning records an operational decision. Keep separate identifiers and timestamps for all three. A map of claims cannot tell us how early a camera must warn a responder.

## What a camera misses

A motion-triggered camera may fail at several stages. An animal can pass outside the field of view, cross before capture, appear as an indistinct partial image or be lost during automated review. Camera health checks address the first stages only in part. Reviewing annotated images measures the later stages. To study animals that never trigger the sensor, use an independent observation method during authorized test periods.

### Does placement change the result?

- In [Ranthambhore, India, f0](https://pmc.ncbi.nlm.nih.gov/articles/PMC8630032/), 31 matched locations per design yielded 25 species each, with only 23 shared. Trail cameras accumulated species faster. Using the larger sample for rates, carnivore detections were higher on trails and ungulate activity profiles differed. Trail units used white flash with a recharge delay, random units infrared with no delay. Hardware and placement varied together. The dry study area also limits transfer to Kerala.
- A [Virginia paired study, a0](https://doi.org/10.1371/journal.pone.0186679) found strong feature effects on capture rates, while richness estimates converged with effort. It used a ten-minute gap without a capture of the same species and 2,742 individual camera-nights across both experiments.
- In [Gabon, a3](https://doi.org/10.1002/rse2.191), nearby trail and systematic cameras produced comparable detection probabilities for most species. Trail placement does not have a universal correction factor. A [review of 266 studies, d0](https://doi.org/10.1111/1365-2664.12432) explains why imperfect detection and the ecological question matter.

**Proposed Kerala test.** Pair a trail station with a nearby independently selected station within each habitat stratum. Match dates, hardware, sensitivity, orientation protocol and service schedule. Randomize device assignment. Log unsafe or inaccessible candidate sites and substitutions. Repeat across wet and dry periods. Compare shared active time within pairs, species-specific detection histories, time of day and the change in species accumulation with effort. Estimate uncertainty across independent stations or blocks, keeping pairs together. Use pilot variation and the smallest decision-relevant effect to plan replication. Do not pool these stations with targeted settlement cameras.

### An effort audit worth building

Tanwar and colleagues (f0, Methods and Table 1) describe 106 trail stations, 25 days and 3,537 trap days. Under their stated paired-station convention, 106 × 25 gives at most 2,650 station-days for one such period. The discrepancy requires clarification. Their 31 random cameras ran for up to 40 days with 1,035 reported trap days. For uncertain identities they grouped successive same-species captures less than 30 minutes apart and collapsed paired views of the same individual. We retain their qualitative findings and avoid reconstructing rates from inconsistent totals.

**BioTrack check** — Compare claimed effort with the sum of deployment windows after removing downtime and merging overlaps at each station. Flag unexplained excess, missing service records and changes from a single to a paired camera. Preserve original and corrected values with reasons. [Worked example and field checklist](phase-1-field.md).

## What we can decide now

| Decision | Recommendation | Evidence that would change it |
| --- | --- | --- |
| First workflow | Import an archived survey, repair metadata, verify encounters and export a traceable report. | Timed observation shows another bottleneck consumes more effort or creates greater harm. |
| Blank filtering | Prioritize review and retain originals. No Kerala-wide blank percentage was established. | Representative consecutive samples show acceptable miss rates, including night and small-animal strata, against agreed limits. |
| Maps | Show effort alongside detections and distinguish unsampled cells. Suppress sensitive locations. | A validated survey model supports additional inference at a specified scale. |
| Alerts | Test stale events, clock drift and duplicate suppression offline. | Responders define an actionable window and a supervised trial demonstrates timely reliable delivery. |
| Procurement | Keep equipment and stack choices open. | Matched local trials quantify energy, reliability, review burden and data loss. |

The main gap is operational evidence. No current Kerala Forest Department operating procedure, field interview, local media benchmark or deployment log was verified. Research papers describe specific studies and cannot establish routine departmental practice.

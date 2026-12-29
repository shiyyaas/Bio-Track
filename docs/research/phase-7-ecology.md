# Phase 7 · Ecological analytics and biodiversity metrics for BioTrack

**Release recommendation.** Give survey leads a verified species list, active effort, encounter rates, observed diversity, accumulation and hourly detection profiles. Put the observations, effort and review status behind every number. Hold back division rankings, population claims and automatic corridor designations. Occupancy estimates belong in a separately reviewed analysis once repeated sampling supports them.

[Calculation rules and field trial](phase-7-protocol.md) · [Evidence and reproduction](phase-7-methods.md) · [Source register](assets/phase-7/sources.csv)

This study extends [Phase 1](phase-1-kerala.md) and the [original research plan](README.md). It includes new calculations from a published Indian study and a fictional survey to test counting rules. No Kerala encounter rate, species population, seasonal change or operational camera performance was measured.

## 1. What should a Kerala field team see?

| Field question | Display first | Check before interpreting |
| --- | --- | --- |
| Did we cover the survey area? | Active station-nights, sites, downtime, unknown effort, review completion and coverage by habitat | Missing cards, incomplete nights and trail placement |
| Which species did we verify? | Species list with evidence, observed richness and unresolved observations by rank | Taxonomic changes, duplicate names, unidentified animals and canopy gaps |
| Is one taxon dominating records? | Event shares and effective numbers of taxa at orders 0, 1 and 2 | Counts depend on detectability, trigger behaviour and encounter rules |
| Are we still finding species? | Station accumulation and uncertainty, plus a separate effort curve | Added sites sample new habitat. Extra nights revisit existing habitat |
| When are animals recorded? | Hourly events, working hours, detection profile and sample size in IST | Clock offset, night flash, sampling schedule, canopy position and rain |
| Has anything changed? | Paired station-season comparisons, with effort and interval sensitivity | Hardware, model, review policy, vegetation and design changes |
| Where should we investigate? | Restricted station summaries and coarse public aggregates with uncertainty | Concentrated survey effort can produce an apparent hotspot |

A survey of ground-level cameras, a canopy study and a set of conflict cameras near farms answer different questions. Preserve these as separate sampling designs. An RRT incident may link to several sightings. Merging notifications for response has no authority to merge biological encounters.

## 2. Equal richness can hide different species

[Tanwar et al. (2021)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8630032/) compared targeted trail placements and random placements in Ranthambhore, Rajasthan. For **31 locations per design**, the authors reported 25 species in each list and 23 shared. That implies two unique to each list, 27 in the union, Jaccard similarity 23/27 = **0.852** and Sørensen similarity 46/50 = **0.920**. Display the changed names alongside similarity. Equal totals can conceal losses and gains.

### New analysis of the full placement table

We extracted the first three trophic groups from Table 1, covering 19 mammal taxa. The table includes **106 trail locations and 31 random locations**. These are different inputs from the matched comparison above. We used the reported number of locations per taxon to calculate the expected number recorded in a random subset of each design's sampled locations.

![Expected taxa with increasing numbers of trail and random locations](assets/phase-7/accumulation.svg)

[Table extract](assets/phase-7/ranthambhore.csv) · [Calculated curve](assets/phase-7/accumulation.csv). At 31 locations the trail expectation is **16.77 of the selected taxa**, against 15 recorded across the entire random set. The expected trail subset draws from all 106 locations. It does not recreate the authors' geographically matched subset. No extrapolation beyond observed locations is shown.

| Full design, selected mammals | Events | Observed taxa | Shannon H′, nats | Effective taxa q=1 | Effective taxa q=2 | Pielou evenness |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Trail | 4,954 | 19 | 2.222 | 9.22 | 6.85 | 0.755 |
| Random | 1,056 | 15 | 1.338 | 3.81 | 2.80 | 0.494 |

[Calculated diversity](assets/phase-7/diversity.csv). Spotted deer and sambar account for 877 of 1,056 random-design events (83.0%) and 2,218 of 4,954 trail events (44.8%). This helps explain the difference in effective diversity. The statistics describe how observations are distributed among taxa. They cannot establish which landscape supports more animals.

**Why this comparison matters for Kerala.** The study targeted large carnivores on trails with paired cameras and used different equipment at random placements. At night the trail cameras needed 8–10 seconds between photographs while the infrared random cameras used a no-delay setting. Duration and location count differed too. The publication reports 3,537 trail trap-days and 1,035 random trap-days and generally groups successive same-species captures less than 30 minutes apart when identity is uncertain. Its trail effort figures require clarification before rate replication, as detailed in the [methods](phase-7-methods.md). We used counts and recorded locations only. A survey team cannot correct these design differences simply by dividing by nights.

## 3. What changes when BioTrack changes a counting rule?

The following experiment uses [21 fictional observations](assets/phase-7/example.csv) of one taxon at four single-camera stations. Of 16 scheduled nights, 13 were confirmed active, one was lost and two were uncertain. Each night here equals 24 operating hours. Compare time since the previous observation with time since the last retained encounter. Equality starts a new event. No identity overrides were used.

![Twelve synthetic rate estimates for three intervals, two time references and two effort assumptions](assets/phase-7/sensitivity.svg)

[Station and pooled calculations](assets/phase-7/rates.csv). Under the previous-observation rule, 15, 30 and 60 minutes yield 21, 15 and 8 encounters on the same 13 confirmed camera-trap nights. The corresponding RAI values are **161.54, 115.38 and 61.54** per 100 nights. Rates may exceed 100 because multiple encounters can occur in one night. At 30 minutes the last-retained rule yields 17 events and 130.77 per 100 nights. Holding the 15 events fixed while treating two uncertain nights as active reduces the first 30-minute rate to 100.00. If media are missing too, the event total may also be unknown.

A chain at 06:00, 06:20 and 06:40 illustrates the choice. At 30 minutes each observation is close to the preceding one, producing one event. Relative to 06:00 the third observation starts another. An operational grouping rule cannot guarantee biological independence.

![Three fictional station grids showing sensitivity to gap and activity assumptions](assets/phase-7/maps.svg)

Station B falls from 400 to 100 per 100 nights when the gap increases from 30 to 60 minutes, using two confirmed active nights there. Station A stays at 100 over four active nights. B's apparent lead disappears. Display the event count and denominator, filter out inadequate support under a pre-agreed rule and distinguish sampled zero from missing effort. This diagram contains no real geography.

![Hourly synthetic event counts using two encounter intervals](assets/phase-7/hours.svg)

[All hourly calculations](assets/phase-7/hourly.csv). With equal effort across the clock, 00:00 and 06:00 tie at four event starts each at 30 minutes. At 60 minutes the counts become two and three. The grouping runs across midnight. A chart that resets events at midnight would apply a different ecological rule.

## 4. Interpreting Kerala records

- [Wayanad](https://doi.org/10.11609/jott.3651.10.1.11218-11225) reported nocturnal civets and diurnal mongooses in a November–February sample. Use those findings to check clock settings and coverage of day and night. A daytime civet record deserves inspection without automatic rejection.
- [Nelliampathy](https://doi.org/10.11609/jott.7012.13.11.19466-19474) reported greatest activity overlap for brown palm and small Indian civets and least for stripe-necked mongoose and small Indian civet. Test these comparisons on verified records at shared stations and seasons. Temporal overlap alone cannot establish competition or avoidance.
- [Phase 6](phase-6-identification.md) found no exact stripe-necked mongoose or Nilgiri marten labels in either reviewed SpeciesNet list. Requiring a model species label before review would bias the entire community analysis. Audit likely blanks and mislabelled look-alikes. Recalculate after corrections, preserving prior versions.
- [Bajaru et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC7577471/) combined spatial and temporal replicates in a Western Ghats study of the Mumbai region. Their pooled seasons and mixed survey methods are important design choices. For a Kerala monsoon comparison, retain seasons explicitly and assess whether site use is stable within each period.
- [Broadley et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC6953673/) show how density-dependent movement can distort detection rates. A seasonal elephant increase at fringe cameras may reflect movement, food availability or camera access. It cannot by itself establish population growth or predict village risk.

**Decision for a pilot.** Ask a forest division to reproduce one existing survey summary using its original protocol. Compare that result with a second calculation using matched sites and documented operational hours. Show which taxa and hotspots change under alternative assumptions. If the interpretation changes, present the competing estimates and explain why a single ranking is unreliable.

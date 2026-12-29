# Phase 8 · GIS and spatial wildlife analytics for BioTrack

**Decision for the first field trial.** Show verified detections beside camera effort, preserve the capture location and its uncertainty, and let officers review versioned response zones. Keep movement hypotheses and reported incidents on separate layers. A camera can establish where an observation was made. It cannot locate the animal now or establish a route from two time-ordered sightings.

[Field and GIS protocol](phase-8-protocol.md) · [Evidence and reproduction](phase-8-methods.md) · [GIS-ready Kerala grid](assets/phase-8/kerala-grid.geojson) · [Source register](assets/phase-8/sources.csv)

The new results below come from public land-cover data and fictional station experiments. No private camera positions, wildlife tracks, household locations or operational alert zones were used. Technology choices remain open.

## 1. Start with the decision behind each map

| View | What the user can answer | Essential context |
| --- | --- | --- |
| Deployment and effort | Which stations were working during the survey? | Deployment dates, outages, missing media, review completion and placement purpose |
| Verified observations | Where and when was a species recorded? | Taxon rank, event rule, source frame, position uncertainty and verification state |
| Comparable detection rates | Which sampled cells recorded more encounters per unit of effort? | Active nights, sites, comparable habitat and camera design, sensitivity to grid and season |
| Reported conflict | Where were loss, injury or property incidents recorded? | Event location versus reporting office, exposure, reporting coverage and severity |
| Potential connectivity | Where would competing movement assumptions suggest a field check? | Habitat model, barriers, uncertainty, season and independent movement evidence |
| Current response | Which fresh observations merit restricted review? | Capture age, clock quality, zone version, uncertainty, responsible team and acknowledgement |

Keep historic playback separate from live response. Playbacks should show station activation, gaps, event age and spatial precision. Never animate a line between unrelated camera sightings as an observed animal path.

## 2. Kerala land-cover audit

We sampled **620,878 valid points** in a historical Kerala outline using four ESA WorldCover 2021 v200 tiles. The source has nominal 10 m resolution. We sampled every 250 m and aggregated into 10 km squares for a reconnaissance map. No animal or incident data enter the calculation.

![Kerala grid showing sampled tree cover, cropland and built-up shares](assets/phase-8/kerala.svg)

[Open the GeoJSON layer](assets/phase-8/kerala-grid.geojson) · [Block counts](assets/phase-8/cells.csv) · [All classes and sampling offsets](assets/phase-8/landcover.csv). Grey cells have fewer than 100 valid samples. Blank space has no mapped block. Full squares can extend across the coast or state edge. The sampling mask uses a 2011 community boundary. It has no operational or legal authority.

| WorldCover class | Valid points in class | Share at 250 m | Range across four 500 m offsets |
| --- | ---: | ---: | ---: |
| Tree cover | 533,138 | 85.87% | 85.76–85.93% |
| Grassland | 29,627 | 4.77% | 4.75–4.79% |
| Cropland | 21,291 | 3.43% | 3.41–3.45% |
| Built-up | 16,921 | 2.73% | 2.66–2.83% |
| Permanent water | 15,756 | 2.54% | 2.52–2.56% |

**The tree-cover percentage is a satellite class share.** The class alone cannot distinguish native forest from tree plantations or wooded farms, establish forest tenure, or prove habitat quality. A small built-up fraction does not establish low human exposure. A sampled road or river gap can disappear at 250 m spacing. The small variation among offsets measures grid sensitivity only. It cannot detect systematic classification errors, estimate local accuracy or update 2021 conditions.

For Wayanad and Periyar, first compare tree-class samples with field-verified natural forest, plantations and mixed farms. For high-elevation Munnar landscapes, preserve grassland and shola distinctions. For Silent Valley, consider canopy survey coverage separately from ground-camera coverage. These are proposed validation strata. The state grid cannot establish habitat conditions at any station.

The [ESA data guide](https://esa-worldcover.org/en/data-access) notes different algorithms for 2020 and 2021. A class difference between editions can reflect processing changes. Compare matched products and field checks before attributing change to clearing, restoration or encroachment.

## 3. Where does a hotspot come from?

The [Phase 7 sensitivity study](phase-7-ecology.md) changed time gaps and downtime. Here we hold those constant and change the map. The [fictional network](assets/phase-8/stations.csv) contains 36 single-camera stations, 73 encounters of one taxon and 660 active camera-trap nights. Encounters use a gap of at least 30 minutes since the preceding same-species record at that station. All active periods are assumed reviewed.

![Three synthetic maps comparing counts, rates and a half-cell grid shift](assets/phase-8/grids.svg)

[Calculated cells](assets/phase-8/grids.csv). Two 1 km cells each recorded 12 encounters. One had 115 active nights, the other 40. Their rates were **10.43 and 30.00 per 100 nights**. Moving the grid origin 500 m in both directions produced a maximum of 35.00 based on seven encounters at just two stations over 20 active nights. The pooled network rate stayed 11.06. The map changed without any new observation.

For a survey lead, a useful first click opens the numerator, denominator, contributing stations and last review date. Show surveyed zero, partial review, downtime and unsampled areas separately. Suppress rankings dominated by one station or inadequate effort. Never turn low camera coverage into a low-risk label.

### Choosing an analysis

- **Exploration.** Begin with equal-sized metric cells and raw support. If using hexagons, record resolution, actual area and how edge cells were handled. [H3 cell areas vary](https://h3geo.org/docs/core-library/restable/). For encounter rates the denominator remains operating effort. A cluster icon only summarizes display density at that zoom.
- **Smoothing.** For reviewed events E and active nights T at stations, compare 100 × Σ K(d)E / Σ K(d)T using the same kernel K and bandwidth in numerator and denominator. Mask low support and gaps beyond the surveyed domain. Inspect weight concentration, terrain barriers and changes across bandwidths. A point-only density surface can reproduce camera placement.
- **Statistical clusters.** A [Getis–Ord Gi*](https://pro.arcgis.com/en/pro-app/latest/tool-reference/spatial-statistics/hot-spot-analysis.htm) analysis needs defensible neighbours, a meaningful null and adjustment for multiple local tests. For unequal effort, consider residuals from an effort-offset model and simulations under that fitted null, retaining station and season structure. Refit each simulation when estimating the null parameters. An arbitrary high-rate colour is descriptive.
- **Predicting outside surveyed cells.** Separate detection from site use with repeated eligible occasions. For conflict, choose an exposure appropriate to the endpoint, such as surveyed household-months or cultivated hectare-months. Test against a simple historical or exposure-only baseline using geographically separated validation. Without exposure show reported counts and data gaps.

## 4. Movement and conflict answer different questions

[Morrison et al.](https://doi.org/10.1016/j.gecco.2025.e03742) modelled 1,942 negative elephant interactions in Wayanad over 2011–2023. Their indexed abstract reports different seasonal patterns, human population density as the leading predictor and mean AUC 0.91 and TSS 0.73. These describe the study's models. They do not establish a calibrated probability at a particular household, camera or future hour. [Phase 2](phase-2-conflict.md) found other record totals and reporting limitations. Reconcile case definitions before overlaying sources.

[Vasudev et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC9910505/) studied the connectivity–conflict interface in southwestern India. Their model used landscape resistance, movement and conflict processes. Among 9,100 interviews, 2,662 reported elephant use and 1,804 of those reported conflict. They separately evaluated predictions with questionnaire data and 951 media records against 10,000 background points. Background points can contain unreported conflict.

| Validation comparison from Table 1 | One-year AUC | Long-term AUC |
| --- | ---: | ---: |
| Questionnaire, preceding year | 0.68 | 0.64 |
| Media, all outcomes | 0.67 | 0.61 |
| Media, crop damage | 0.65 | 0.61 |
| Media, elephant mortality | 0.91 | 0.77 |

Outcomes, time horizons and reporting processes change performance. A score for mortality cannot stand in for crop damage. These studies use different regions and validation designs, so comparing their AUCs as a model ranking would be misleading.

| Movement evidence | Recorded harm | Proposed investigation |
| --- | --- | --- |
| Strong | Frequent | Review exposure and field-confirmed crossing constraints with local communities |
| Strong | Few reports | Check reporting coverage and existing coexistence practices before considering interventions |
| Weak | Frequent | Investigate local foraging, barriers, spatial reporting error and missing movement evidence |
| Weak | Few reports | Check survey completeness before reducing monitoring |

### What would justify a corridor hypothesis?

1. Define focal species, season, movement purpose and habitat patches with local ecologists. Avoid drawing endpoints from the same sighting clusters used for validation.
2. Compare straight-line distance with least-cost paths and [circuit-based connectivity](https://docs.circuitscape.org/Circuitscape.jl/stable/). A least-cost line optimizes assumed travel cost. Circuit current represents alternatives under a chosen network and source configuration. Neither output is an observed crossing frequency.
3. Fit competing resistance assumptions for plantation permeability, roads, fencing, terrain and seasonal water. Distinguish unknown barrier condition from impassable. Check raster resolution, diagonal movement, extent and alternative core patches. Report where predicted routes disagree.
4. Hold out independent crossings, signs, permitted telemetry or appropriate genetic evidence. Check predicted and low-scoring places with comparable survey effort. Time-separated camera observations can support site use while leaving direction uncertain.
5. Seek local and community review before changing management. A [South India corridor study](https://pmc.ncbi.nlm.nih.gov/articles/PMC12457454/) documents consequences for agrarian livelihoods. A model cannot establish land rights, authorize restrictions or justify displacement.

An [elephant sign survey in Karnataka](https://doi.org/10.1371/journal.pone.0133233) found replicate detection probabilities of 0.56–0.88 and estimated that ignoring detection would underestimate distribution by 16%. Those values belong to that sign survey. A [Nilgiri tahr study](https://pmc.ncbi.nlm.nih.gov/articles/PMC7800121/) found genetic differentiation across the Palghat Gap. Genetic structure integrates a different timescale from current camera observations. Reuse neither an elephant resistance surface for tahr nor a historical genetic separation as a current alert boundary.

**Next field decision.** Run the [restricted pilot](phase-8-protocol.md) with approved layers and test recipients. Publish only reviewed aggregates. If credible choices of grid, effort or movement assumptions change the conclusion, show the alternatives and request field verification.

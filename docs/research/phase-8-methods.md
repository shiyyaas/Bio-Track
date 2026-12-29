# Phase 8 · Evidence and reproduction notes

[GIS report](phase-8-gis.md) · [Field protocol](phase-8-protocol.md) · [Source register](assets/phase-8/sources.csv) · [Search log](assets/phase-8/search.csv) · [Input URLs and SHA-256](assets/phase-8/inputs.csv)

## Research scope

Targeted review on 29 December 2026 UTC. We checked CORE, research and evidence indexes, history, the [regional review](phase-1-kerala.md), [incident evidence](phase-2-conflict.md), [response rules](phase-2-pilot.md) and [Phase 7 analysis code](assets/phase-7/analyse.py). Earlier work varied time and downtime. This study adds a real environmental grid, spatial aggregation sensitivity, coordinate and boundary checks, movement evidence and release controls.

Exa returned seven results on Western Ghats movement and conflict. Its Kerala government map query reached the free limit. Europe PMC returned 30, 11 and 40 records with a 40-result cap. We filtered titles for Indian connectivity, seasonal conflict, independent validation and spatial sampling. The search log gives raw discovery counts. We grouped duplicate studies by DOI or article ID, treated linked data as part of the same study and excluded unrelated clinical, genetic and overseas records from the local inference. We did not download the Figshare conflict coordinates. Additional checks used publication references, linked documentation and government catalogues. This was not an exhaustive search.

- [Vasudev et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC9910505/) was located through Exa and checked against the full text. The report transcribes selected Table 1 AUC values under the paper's 0.97 annual survival assumption. The independent samples have different controls. No model was refit. [Morrison et al.](https://doi.org/10.1016/j.gecco.2025.e03742) was checked at indexed abstract level. Its Wayanad results carry forward the Phase 2 limitations.
- The linked Karnataka elephant survey used signs including fresh dung. The Palghat tahr study used mitochondrial evidence. The South India agrarian study addresses social consequences. These are distinct lines of evidence. None provides an operating geofence for BioTrack.
- The methods register includes technical documentation for distance, topology, grids, Gi*, georeferencing, offline use and connectivity. The spatial cross-validation paper was reviewed at abstract level. Reference implementations define testable behaviours without choosing an application stack.
- The [Survey of India](https://surveyofindia.gov.in/pages/administrative-boundary-data-base-abdb-) catalogue and [Bhuvan](https://bhuvan.nrsc.gov.in/bhuvan_links.php) are acquisition leads. Direct checks of Kerala Forest Department and Kerala Spatial Data Infrastructure pages did not yield verified downloadable operational boundaries. The [2021 guidelines](https://surveyofindia.gov.in/pages/new-guidelines-on-geospatial-data-2021) and [2022 policy](https://www.surveyofindia.gov.in/pages/national-geospatial-policy-2022) landing pages were accessible, but the linked PDFs were not retrieved. Obtain current official requirements, zone authority and release permission before field deployment. No legal clearance or officer approval is implied.

## Repeat the land-cover audit

The original analysis used GDAL 3.10.3 command-line utilities, Python 3.12 and NumPy 2.3.5. No BioTrack application or research build was compiled. Use a clean scratch directory. Download the five URLs in [inputs.csv](assets/phase-8/inputs.csv) under their listed filenames, including the extensionless boundary file. The scripts read public files and write intermediates and results to the current directory. Keep the large inputs and scratch files outside the repository.

```sh
assets=/path/to/Bio-Track/docs/research/assets/phase-8
python3 "$assets/sample.py" /path/to/downloads
python3 "$assets/summarize.py" sample.asc
python3 "$assets/export.py"
python3 "$assets/sensitivity.py"
for f in landcover.csv cells.csv kerala.svg kerala-grid.geojson stations.csv grids.csv grids.svg edge.csv scale.csv
do
  diff -u "$assets/$f" "$f"
done
```

To redraw the map without the source rasters, copy [cells.csv](assets/phase-8/cells.csv) to a scratch directory and run summarize.py without arguments. Exporting the GIS polygons still needs gdaltransform.

1. [sample.py](assets/phase-8/sample.py) verifies the SHA-256 of the geoBoundaries gbOpen IND ADM1 historical snapshot and four 2021 WorldCover v200 GeoTIFFs. We selected IN-KL and used tiles N06E075, N09E075, N12E072 and N12E075. The source grid uses geographic coordinates. GDAL mosaics the files and samples to a metre-based EPSG:32643 grid with 250 m aligned pixels, nearest neighbour, no overview and exact transformer evaluation. The cutline masks exterior points. Zero denotes no data. Nearest neighbour preserves class codes and can miss fine features.
2. [summarize.py](assets/phase-8/summarize.py) reads the 1,118 × 1,991 grid. The origin at its lower left is 485,500 m east and 917,000 m north. Rows run south from the upper edge. [Class shares](assets/phase-8/landcover.csv) divide each code count by all nonzero values. The four 500 m variants use alternating row and column parities on this same grid. They partition the sample. Their ranges are sensitivity diagnostics, not independent confidence intervals.
3. Groups of 40 × 40 points produce 481 nonempty 10 km blocks. The last row and column can be partial. All valid points contribute to statewide shares. The [map](assets/phase-8/kerala.svg) colours the 32 blocks below 100 points grey, an illustrative support threshold. Zero values within a supported block indicate no sampled point of that class.
4. [export.py](assets/phase-8/export.py) transforms the four corners of each full square into longitude and latitude with six decimal places. [GeoJSON](assets/phase-8/kerala-grid.geojson) contains full grid footprints, not clipped outlines. Connect corners with straight edges for display. Use the projected originals for measurements. Load the file as a vector layer and style tree_pct, cropland_pct or built_pct with breakpoints at 1, 5, 15, 50 and 85 percent. Null percentages mark low support. The valid field counts sampled points, and the percentages use the same within-mask denominator. Never use the footprints as jurisdiction boundaries.

## Reproduce the fictional calculations

[sensitivity.py](assets/phase-8/sensitivity.py) defines all synthetic inputs and has no external dependencies. It aggregates [stations](assets/phase-8/stations.csv) with floor((coordinate + shift) / 1000) on each axis. The [map](assets/phase-8/grids.svg) uses zero and 500 m shifts. [Rates](assets/phase-8/grids.csv) are 100 × sum(events) / sum(active nights). Observation totals are invented after grouping with a 30-minute previous-observation rule. The illustration does not estimate statistical significance. The display cutoffs of 12 events and 25 per 100 nights carry no ecological recommendation.

The [boundary table](assets/phase-8/edge.csv) varies the signed distance around ±40 m, the sum of three illustrative bounds. No operational zone is represented. For the [scale table](assets/phase-8/scale.csv), multiply map distance by cos(latitude) / √(1 − e² sin²(latitude)) using WGS84 eccentricity squared 0.0066943799901413165. This is the ratio of ellipsoidal parallel length to [Web Mercator](https://epsg.io/3857) easting difference at constant latitude. It does not address slope, route distance or north–south distortion.

## Attribution and reuse

- © ESA WorldCover project 2021 / Contains modified Copernicus Sentinel data (2021) processed by ESA WorldCover consortium. [WorldCover 2021 v200](https://doi.org/10.5281/zenodo.7254221), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). We sampled, masked, aggregated and recoloured the class map. See [ESA terms](https://esa-worldcover.org/en/data-access) and [class legend](https://developers.google.com/earth-engine/datasets/catalog/ESA_WorldCover_v200).
- DataMeet India community via [geoBoundaries](https://www.geoboundaries.org/api/current/gbOpen/IND/ADM1/), IND-ADM1-93758946, 2011. The metadata list [CC BY 2.5 India](https://creativecommons.org/licenses/by/2.5/in/). We selected Kerala as the sampling mask and derived coarse blocks. The exact download is pinned in the input register. Retain both credits with the derived map, tables and GeoJSON.
- The invented examples, calculations and SVG designs are original. Other papers and documentation are linked with factual summaries only. No third-party figures, restricted boundaries, basemap tiles, incident locations or field media are redistributed.

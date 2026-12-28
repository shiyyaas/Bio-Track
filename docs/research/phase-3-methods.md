# Phase 3 · Data audit and reproducibility

[Findings](phase-3-datasets.md) · [22 catalogue entries](assets/phase-3/catalogue.csv) · [Search and access log](assets/phase-3/search.csv)

## Discovery and limits

28 December 2026, workspace UTC clock. The repository already covered survey practice, Camtrap DP, iWildCam 2020 and conflict studies. We examined dataset records, manifests, licensing and regional coverage. This targeted search cannot establish that an unindexed, private or differently named resource does not exist.

The log contains exact encoded retrieval URLs and page sizes. Nine DataCite dataset searches covered camera traps, Western Ghats mammals, Kerala, Wayanad and bird data. We inspected titles and selected descriptions. GBIF dataset searches used the first 100 results at most, screened for relevant names and descriptions. Dryad, Kaggle, Hugging Face and LILA supplied additional leads. Returned counts measure search pages, not unique studies. Geographic keyword hits included cardamom plantations and tourism. Exclude irrelevant records, generic occurrence downloads with no verified sampling frame and synthetic data from field evidence. Collapse concept and version DOIs and flag probable GBIF mirrors before splitting. The catalogue counts entries, including derivatives.

Direct access to Wildlife Insights and Zenodo searches failed even after retry. DataCite exposed Zenodo descriptions. Dryad allowed some metadata and inventories but restricted the selected CSV bodies and several version lists. The Kaggle endemic bird manifest lists nine JPEG names and an uploader licence, with insufficient evidence of original photo rights or capture methods. No restricted archive was copied. No institution was contacted.

## GBIF analysis

1. Select the seven [core](../../CORE.md) groups and additional regional taxa from earlier discussions and the Phase 1 lists. This is a purposive 20-group panel, not a complete species checklist.
2. Use [GBIF species matching](https://api.gbif.org/v1/species/match?name=Herpestes%20vitticollis) and record the returned species key. A fuzzy match for Urva vitticolla was resolved through Herpestes vitticollis, key 2434293. The initial literal name gave zero, the key returned 25. Nilgiritragus hylocrius maps to Hemitragus hylocrius. Bos gaurus maps into the broader Bos frontalis group. Keep the original name and request expert reconciliation before training. These are GBIF query mappings, not taxonomic rulings.
3. Run each exact [coverage query](assets/phase-3/coverage.csv) with country IN, stateProvince Kerala, mediaType StillImage and the species key. Use counts and facets only. No date, captive status, location-quality or observer filters. The state field is a submitted label, not a polygon. Missing state values and mislabelling affect results. The counts may include specimens, captive animals, duplicate observations and multiple views. The 2,872 are summed query hits, without deduplication across contributors.
4. For Valparai use the machine-observation species facet for the single NCF dataset (vp in the log). Match the same species keys. Zero means no returned match. Unresolved taxa may be omitted. For SWG only eurasian_wild_pig, sambar and leopard_cat were manually aligned. Blank cells indicate no selected mapping. Do not combine columns across sources.
5. The original chart sorts by Kerala count. Bar widths in pixels are 260 × count / 638 for GBIF and 260 × sequences / 837 for WCS. A dash indicates no exact match. All CSVs and the chart exclude coordinates, observer identities, filenames of field media and individual occurrence links.

## Licence comparison

For the first seven rows in the coverage matrix, remove facets and request limit=20, default order and offset zero. Compare the occurrence licence with each StillImage item's licence, normalizing Creative Commons URL paths to their licence family. [Counts by family](assets/phase-3/media-terms.csv) use zero for CC0. Sample size repeats across a taxon's rows and must be counted once. Sum media entries across rows and count those with different families. The sample comprised 129 records, 246 media entries and 15 differences. This convenience sample establishes that mismatches occur. It cannot estimate their prevalence. One entry carried BY-NC-ND terms. Check [iNaturalist's content licensing guidance](https://help.inaturalist.org/en/support/solutions/articles/151000175695-what-is-a-license-) and the original file at acquisition. No photographs were downloaded for this check.

GBIF occurrence terms across the panel were 129 CC0, 743 CC BY and 2,000 CC BY-NC. These numbers refer to records only. Dynamic results can change. Obtain a [GBIF download DOI](https://www.gbif.org/citation-guidelines) and attribution list for any frozen research corpus. Follow provider terms for the individual assets.

## Camera data checks

[WCS annotation archive](https://storage.googleapis.com/public-datasets-lila/wcs/wcs_camera_traps.json.zip), version 1.0, 2019. The inspected ZIP SHA-256 was `bf5f1591fcb16c9fb7627e3cb6579fd791a9923a0ecee5d0e3d18097877a513d`. The [audit script](assets/phase-3/wcheck.py) reads this ZIP named labels.zip alongside [the exact labels](assets/phase-3/targets.txt) in a private scratch directory. It loads the full JSON in memory and writes only [grouped results](assets/phase-3/wcs-summary.csv). The ZIP stays outside Git.

Join category IDs to annotation rows and image IDs, counting each image once per selected label. Count unique seq_id and location values within each label. No matched row had a corrupt flag. This does not verify image quality. Compare with the [WCS list](https://storage.googleapis.com/public-datasets-lila/wcs/wcs_specieslist.csv) and [SWG list](https://storage.googleapis.com/public-datasets-lila/swg-camera-traps/swg_camera_traps_classes.txt). No pixel, bounding box, modality or EXIF audit was performed. Exact labels can miss synonyms and higher-rank annotations.

**Credit and reuse.** Aggregate analysis by BioTrack based on GBIF contributors including iNaturalist and Nature Conservation Foundation, Wildlife Conservation Society and Saola Working Group. WCS and SWG declare [CDLA Permissive 1.0](https://cdla.dev/permissive-1-0/). Retain required notices when sharing data. The catalogue records declared terms rather than granting new rights. No third-party image, individual-level field record or original archive is redistributed.

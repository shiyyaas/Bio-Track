# Phase 8 · GIS field protocol and acceptance tests

[Spatial study](phase-8-gis.md) · [Data and sources](phase-8-methods.md) · [Response pilot](phase-2-pilot.md) · [Effort rules](phase-7-protocol.md)

**Proposed pilot.** No live notifications, real RRT zones or private locations were used. A Kerala division survey lead and response coordinator should first reconcile the same historical deployment independently. A disagreement about jurisdiction, timing or geometry should remain visible until resolved.

## 1. Build a layer register

| Layer | First source to check | Acceptance decision |
| --- | --- | --- |
| Administrative areas | [Survey of India ABDB](https://surveyofindia.gov.in/pages/administrative-boundary-data-base-abdb-) lists state, district, subdistrict and village products | Match vintage and IDs. Confirm permitted use, scale and authoritative boundaries before publication |
| Forest divisions, ranges, beats, protected areas and response jurisdictions | Request approved, dated GIS files and orders from the Kerala Forest Department and relevant custodians | Reconcile forest and civil jurisdictions independently. Do not substitute an administrative district or digitized visitor map |
| Roads, barriers, settlements and access | Field teams, local bodies, road authorities and [Bhuvan](https://bhuvan.nrsc.gov.in/bhuvan_links.php) as a discovery portal | Verify seasonal closures, gates, bridges, fences, inspection dates and access rights. Euclidean proximity cannot establish travel time |
| Habitat context | [WorldCover](https://esa-worldcover.org/en/data-access) and approved local vegetation maps | Check class definitions, year, projection, pixel scale, mixed land cover and errors by habitat |
| Elevation, slope and drainage | [Copernicus DEM](https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM) and local hydrology | A surface model includes vegetation and structures. Verify vertical reference, units and drainage in the field |
| Stations, detections and survey effort | Deployment log, field fixes, EXIF and adjudicated observations | Reconcile time, location, device changes, outage intervals, placement purpose and privacy |
| Incidents and exposure | Authorized incident logs and independent surveys | Separate harm type, event date, report date, location precision and reporting process. Retain village or polygon precision when all that is known |

Record source, custodian, version, valid dates, acquisition time, licence, permitted distribution, attribution, intended scale, source CRS, uncertainty, processing history, checksum and refresh owner. Mark missing rights as unresolved. A viewable web layer does not establish permission to cache or republish it.

## 2. Establish a defensible point

- **Deployment** binds a camera to a station for a half-open interval [start, end). A moved camera starts another deployment. Store original reference system, raw fix, validated WGS84 position, horizontal uncertainty, fix method, measured time and precision of the measurement. Keep restricted originals separate from shared derivatives.
- **Media** retain capture time and offset, upload time, device identity, EXIF provenance and the deployment valid at capture. Parse degrees, minutes, seconds and hemisphere signs. Compare embedded coordinates with the surveyed deployment. If their uncertainty regions are incompatible, quarantine the disagreement for correction. Missing GPS can fall back to a verified contemporaneous deployment. Never substitute its newest location.
- **Observation** refers to its camera evidence, event grouping and review revision. A device fix describes the camera. Bearing, view angle, trigger range and animal distance are distinct evidence. Unknown range should remain unknown.
- **Zone** stores geometry, decision purpose, effective dates, approver, version and overlap precedence. Store each spatial decision with the exact point revision, zone revision, rule, time and reason. Editing a polygon must not rewrite incident history.

Follow [Camtrap DP](https://camtrap-dp.tdwg.org/data/) for deployment coordinates and coordinateUncertainty in metres. Preserve missing uncertainty as unknown. Unit-test GeoJSON as **[longitude, latitude]** per [RFC 7946](https://www.rfc-editor.org/rfc/rfc7946). A reversed Kerala pair can still be globally legal. Check against the intended landscape and test known control points, including legitimate cross-border deployments. Flag zero placeholders and impossible jumps.

### Distance and area

Use a checked metre-based projection for local calculations or spheroidal distances for geodetic coordinates. The sampled Kerala outline lies in the 72°–78° E range of [WGS 84 / UTM zone 43N](https://epsg.io/32643). Validate cross-zone projects separately. Use an appropriate equal-area projection or geodesic areas for formal area accounting. Avoid raw degree buffers. Coordinate transformation changes values. Merely changing a CRS label does not.

The [scale example](assets/phase-8/scale.csv) compares an east–west 1,000 m Web Mercator map segment with distance along a WGS84 parallel. At 10° N the latter is 984.91 m, at 12.5° N it is 976.45 m. Direction matters. These figures illustrate a measurement error, never a field buffer recommendation.

For implementation comparisons, [ST_DWithin](https://postgis.net/docs/ST_DWithin.html) uses metres for geography and CRS units for geometry. [ST_Covers](https://postgis.net/docs/ST_Covers.html) includes points on the boundary whereas [ST_Contains](https://postgis.net/docs/ST_Contains.html) excludes a point lying only on that boundary. [ST_IsValid](https://postgis.net/docs/ST_IsValid.html) checks validity. Test holes, self-intersections, multipolygons and overlapping zones explicitly. Keep the authoritative geometry for decisions even when simplifying for display. Index time and spatial candidates, then apply exact checks. These are reference semantics for evaluating any GIS stack.

## 3. Evaluate boundary uncertainty

For a valid zone, let d be distance to its nearest boundary, positive inside and negative outside. Include interior rings. Use the boundary itself for distance because the distance from an interior point to the filled polygon is zero. For a point-based proximity rule use radius minus measured separation instead.

Let u conservatively combine compatible maximum bounds for station position, boundary displacement and, if assessing the animal, observation extent. A receiver's confidence radius may be probabilistic. It cannot automatically be treated as a guaranteed maximum. For unknown bounds, return uncertain. For directional footprints or irregular uncertainty regions, assess the full plausible geometry against the zone.

| Test | Spatial decision | Response handling |
| --- | --- | --- |
| d > u | Inside under stated bounds | Check freshness, live provenance, species policy and human review |
| d < −u | Outside under stated bounds | Record result, retain other applicable rules |
| Equal, overlapping or missing bounds | Uncertain | Route credible fresh hazards to restricted review, avoiding a silent miss |
| Invalid geometry, overlapping unresolved authority or missing deployment | Unresolved | Flag configuration or evidence fault and use the approved fallback |

[Seven synthetic edge cases](assets/phase-8/edge.csv) use a straight edge, a 10 m station bound, 10 m boundary bound and 20 m possible animal offset. A camera 25 m inside can still imply an animal 15 m outside. The exact ±40 m cases go to review. These are invented test values. A single trigger can establish possible presence, never crossing direction. A crossing assertion needs evidence on both sides, timing, identity continuity and a plausible path.

Reject archived imports from live dispatch. Check time quality and expiry before queueing and again on reconnection. Evaluate the zone valid at capture and check current routing authorization before notification. Deduplicate overlapping rules into a single incident with linked reasons. Use only test recipients during replay. A disconnected station cannot guarantee an immediate warning.

## 4. Protect locations across the whole map

Follow [GBIF guidance on sensitive records](https://docs.gbif.org/sensitive-species-best-practices/master/en/). Derive public summaries before sending them to a client. Set species-specific spatial and time resolution with custodians. Restrict precise locations and recent records. Test whether a combination of a rare taxon, timestamp and a small grid reveals one station. Suppress or merge sparse cells and complementary totals. Repeated releases can expose hidden counts through subtraction.

Remove EXIF, filenames, camera identifiers, image backgrounds that reveal landmarks, GPS properties, embedded thumbnails and identifying descriptions from shared derivatives. Check vector tiles, search results, map links, API responses, exports, caches, screenshots and logs. Zoom limits alone do not protect features already downloaded. Keep responder contacts, household details and raw community reports out of public layers. Test revocation, expiry and lost-device recovery.

For poor connectivity compare an approved offline [GeoPackage](https://www.geopackage.org/) with permitted vector or raster tiles. Include version, extent, style, expiry, checksum and last sync time. Test interrupted updates, stale data banners, duplicate edits and device clock drift. [OpenStreetMap's standard tile policy](https://operations.osmfoundation.org/policies/tiles/) prohibits bulk offline downloads from tile.openstreetmap.org. Use properly licensed offline sources. Do not issue third-party map requests that disclose restricted coordinates.

## 5. Validate before promotion

1. **Survey reproduction.** Reconcile a known season's site totals with field logs. Hold the taxon, interval and active nights fixed. Confirm that changing zoom never changes totals, paired views are not duplicated, inactive stations are absent from denominators and unlocated records appear in a separate count.
2. **Map stability.** Repeat with shifted origins, multiple cell sizes, bandwidths, seasons, camera types and plausible outage assumptions. Report overlap of flagged cells on a common support, changes in supported area and leave-one-station-out sensitivity. Compare a simple effort-only baseline. Flag any ranking driven by one site.
3. **Predictive validation.** Hold out complete spatial blocks and a later season. Choose separation using observed dependence and the intended forecasting distance. Tune parameters inside training blocks. Compare calibration, precision–recall, misses at a fixed response workload and uncertainty by division. For presence-only reports, background discrimination cannot establish calibrated absolute risk. See [Roberts et al.](https://doi.org/10.1111/ecog.02881).
4. **Zone replay.** Test all edge cases, holes, relocated cameras, exact activation and expiry, mixed live and archive sources, repeated triggers, two jurisdictions, loss of connectivity and stale fixes. Require zero archive dispatches, traceable decisions and review of every ambiguous test case. Check end-to-end delivery separately.
5. **Release review.** Have a custodian inspect map exports with the original inputs withheld. Confirm there are no exact sensitive features, no unapproved operational geometries and no hidden identifiers. Re-run after taxonomy, zone, map or camera changes. Keep predictions exploratory until independently verified.

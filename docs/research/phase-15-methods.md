# Phase 15 · Evidence, licences and reproduction

[Study](phase-15-reuse.md) · [Component register](assets/phase-15/components.csv) · [Kerala availability](assets/phase-15/kerala-availability.csv) · [Integration plan](phase-15-integration.md)

**Readiness follow-up:** [Gate checklist](phase-15-readiness.md) separates code/weight/data licence decisions and Kerala footage validation from the previously passed synthetic probes. No newly measured wildlife results or legal approvals have been obtained.

## Scope

This pass asks a narrower question than [Phase 4](phase-4-competitors.md) or [Phase 11](phase-11-architecture.md): which software, models, libraries and data can be downloaded, legally reused, modified and self-hosted by BioTrack? It adds a source-availability audit of 16 Kerala systems, a 64-row reuse register, 55 repository licence lookups, 20 search entries and six small integration probes. It does not rerun the product comparison, the detection benchmark or the field trial.

Searches were run on 29 December 2026. GitHub metadata came from the REST API. Licences were read from repository metadata and, where the API returned `NOASSERTION`, from the licence file itself. Kerala system claims were checked against official portals, vendor pages, manuals and credible news reports.

## What each key source establishes, and its limit

| Source | Establishes | Limit |
| --- | --- | --- |
| GitHub REST API repository metadata ([S1–S41](assets/phase-15/sources.csv)) | Licence identifier, stars, archive state and last push for 55 repositories | `NOASSERTION` hides custom terms; stars are not quality; a licence file can change |
| AddaxAI `models.json` ([S2](https://raw.githubusercontent.com/PetervanLunteren/AddaxAI/main/models.json)) | Per-model licence URLs, including CC BY-NC and AGPL | The linked model card is authoritative; a catalogue entry can lag |
| SpeciesNet Kaggle card ([S6](https://www.kaggle.com/models/google/speciesnet)) | Weights are Apache-2.0; 2,000+ labels | The card does not prove accuracy on Kerala species |
| Camtrap DP 1.0.2 profile and example ([S7](https://github.com/tdwg/camtrap-dp)) | The package profile validates; a broken control fails | One example package; no Kerala extensions or camera-specific fields |
| WII M-STrIPES software page and manual ([S47](https://www.wii.gov.in/m-stripes-software), [S48](https://wii.gov.in/uploads/media/software/mstripes/install_desktop.pdf)) | Installer exists; Windows, Java, PostgreSQL and GDAL requirements | No source licence; export format not documented publicly |
| REACH portal and vendor page ([S44](https://research.forest.kerala.gov.in/), [S45](https://leopardtechlabs.com/works/reach)) | Live permit workflow; MongoDB, Node.js, Vue.js | No public API contract or data-sharing terms |
| BIOMIS portal ([S46](https://biomis.nic.in/)) | Portal calls itself an open-source framework | No repository, licence or source archive found |
| WTI HAWK tag page ([S43](https://www.wti.org.in/tag/hostile-activity-watch-kernel/)) | Cloud system, role-based access, DCMS court link | No source, licence or public API documentation |
| WildWatch launch reporting ([S42](https://www.newindianexpress.com/states/kerala/2024/Dec/25/wildwatch-app-to-tackle-human-wildlife-conflicts-in-kerala)) | Vendor is Leopard Tech Labs; state data centre and VAPT | Journalism, not a technical audit |
| EarthRanger and Gundi repositories ([S31–S33](assets/phase-15/sources.csv)) | Apache-2.0, self-hostable, Django and integration-bus scope | Deployment effort is large; EarthRanger web can need Mapbox |

## Search record

The [search log](assets/phase-15/search.csv) holds 20 entries covering GitHub API lookups, GitHub searches, Tavily and Exa queries, and direct checks of CRAN and licence files. Terms covered Kerala systems, camera-trap platforms, detectors, classifiers, annotation, analytics, GIS, alerting, identity and licence files. GitHub searches for WildWatch, HAWK, BIOMIS, Kerala Forest Department and GEC Idukki returned no official repository. The M-STrIPES query returned unrelated repositories, which is recorded as a null result.

The [repository metadata](assets/phase-15/repository-metadata.csv) file is generated from the component list by [github_licence_probe.py](assets/phase-15/poc/github_licence_probe.py). It holds 55 rows with the SPDX identifier, archive state, last push and language.

## Reproduction

Run the format, notification, journal, inference and licence probes from a clean checkout:

```bash
python3 -m venv .venv
. .venv/bin/activate
pip install -r docs/research/assets/phase-15/poc/requirements.txt
python docs/research/assets/phase-15/poc/run_poc.py
```

Regenerate the repository metadata with a GitHub token that has public read access:

```bash
GITHUB_TOKEN=... python docs/research/assets/phase-15/poc/github_licence_probe.py
```

The official run is the `Reuse PoC` workflow in [.github/workflows/reuse-poc.yml](../../.github/workflows/reuse-poc.yml). Run [52516705363](https://github.com/shiyyaas/Bio-Track/actions/runs/52516705363) passed all six probes on `ubuntu-latest` with Python 3.12.16 and uploaded [poc-results.csv](assets/phase-15/poc-results.csv). Local runs used Python 3.13.15 and are not the recorded result. Pinned versions were Apprise 2.4.0, jsonschema 4.26.0, ONNX 1.24.0 and ONNX Runtime 1.32.0.

The Camtrap DP inputs are pinned to commit `af28aef7414b80a4021150e239ded5df2bd776ec`. The profile references the Frictionless data-package schema and a GeoJSON schema over HTTPS, so the first validation needs a network connection. For an offline deployment, vendor those schemas and resolve them with a local JSON Schema registry.

## Reuse terms

| Licence | Obligation for BioTrack | Use in the proposed core |
| --- | --- | --- |
| MIT, BSD-2, BSD-3, Apache-2.0 | Keep the notice and licence text; state changes | Yes |
| PostgreSQL, public domain | Attribution-style notice; no copyleft | Yes |
| LGPL-2.1-or-later | Share changes to the LGPL library; allow relinking | FFmpeg, if built LGPL-only |
| GPL-2.0, GPL-3.0, GPL (>=2), GPL (>=3) | Share modified code when distributed; no network clause | Separate services: camtrapR, PostGIS, Timelapse |
| AGPL-3.0 | Source offer to network users of modified code | Avoid in the core; legal review only |
| CC BY 4.0 | Attribution and indication of changes | GBIF taxonomy snapshot |
| CC BY-NC 4.0 | Non-commercial only; no additional restrictions | Not in a redistributed core; legal review |
| CC BY-SA 4.0 | Share-alike on adaptations | Avoid model integration |
| BSL-1.1, Sustainable Use License | Time- or use-limited; not OSI open source | Reject |
| Proprietary / no licence | No reuse without written permission | Kerala systems: link only |

This table is a screening summary, not legal advice. A qualified reviewer must confirm the distribution model, the network-use question and whether a government deployment counts as commercial.

## Protocol results

| Probe | Result | Evidence state |
| --- | --- | --- |
| P1 Camtrap DP 1.0.2 | Pass; official example valid, broken control rejected | T |
| P2 Apprise | Pass; four schemes parsed, no message sent | T |
| P3 SQLite WAL | Pass; crash rollback, resume, two duplicate files skipped | T |
| P4 ONNX Runtime | Pass; synthetic graph, mean 0.009 ms, about 133 MB peak RSS in CI | T |
| P5 Licence gate | Pass; 49 ok, 10 review, 3 blocked, 2 build | T |
| P6 FFmpeg | Pass in CI; four JPEG frames from a synthetic clip | T |

The probes do not establish wildlife detection accuracy, camera compatibility, GPU throughput, database performance or alert delivery. P4 runs a synthetic Add graph, not MegaDetector. P2 parses notification URLs but sends nothing. P3 uses three small files, not a full SD card.

## What this evidence cannot establish

- Whether MegaDetector or SpeciesNet is accurate enough on Western Ghats species, night images and small mammals.
- Whether AddaxAI preserves corrections, unknown labels and effort through a full round-trip.
- Whether a CC BY-NC model may be used by a government department or redistributed to another department.
- Whether KFD will grant an API or data-sharing agreement for HAWK, WildWatch or REACH.
- Whether the target hardware meets the response-time requirement under concurrent survey and live workloads.
- Whether any unpublished Kerala source exists. The finding is "no public source found", not "no source exists".

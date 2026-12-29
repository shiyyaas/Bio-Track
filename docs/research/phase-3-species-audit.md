# Phase 3 · Target species audit: names, status and legal schedule

[Phase 3 study](phase-3-datasets.md) · [Phase 6 study](phase-6-identification.md) · [Data](assets/phase-3/species-audit.csv) · [Sources](assets/phase-3/audit-sources.csv) · [Project scope](../../CORE.md)

**Decision** — Adopt one canonical species key for all BioTrack records (the GBIF accepted taxon key), keep an alias table for every synonym and legal/vernacular name, and display conservation status and the current Wildlife (Protection) Act schedule from that keyed record. Do not join records, labels or dashboard rows on a bare scientific-name string. Of the 20 targets, 18 are in Schedule I and 2 in Schedule II of the 2022 schedules, and three sit under a different accepted name in the GBIF backbone than in the IUCN assessment or the Indian schedule.

This is a desk audit of public taxonomic and legal sources on 29 December 2026. It fixes name and status drift; it measures no Kerala occurrence, no image, no model and no legal clearance. The IUCN Red List API returned HTTP 403 to scripts, so IUCN categories were compiled from the assessments cited in Wikidata; the CITES column is secondary and must be confirmed before any permit or transfer decision. The legal schedule is transcribed from the consolidated Act, not from a lawyer's opinion.

## 1. The name is the join key, and three names disagree

Phase 3 counts Kerala records with the GBIF backbone, Phase 6 maps model labels to species, and the encyclopedia and alerts name species to people. All three depend on the same key. Three of the twenty targets do not have one name across the sources that matter:

| Repo target | GBIF accepts | IUCN uses | WPA 2022 lists | Consequence if keyed on the wrong string |
| --- | --- | --- | --- | --- |
| *Nilgiritragus hylocrius* (Nilgiri tahr) | *Hemitragus hylocrius* | *Nilgiritragus hylocrius* | *Nilgiritragus hylocrius* (#156) | A GBIF join on the IUCN name returns nothing; a label mapped to *Nilgiritragus* misses the GBIF key |
| *Urva vitticollis* (stripe-necked mongoose) | *Herpestes vitticollis* | *Herpestes vitticollis* | *Urva vitticolla* (#102, spelling differs) | Records split across two genera; the schedule lookup fails on the GBIF name |
| *Bos gaurus* (gaur) | *Bos frontalis* (as *B. f. gaurus*) | *Bos gaurus* | *Bos gaurus* (#175) | Gaur records merge with domestic/gayal *Bos frontalis* if keyed on the GBIF name |

Phase 3's own `coverage.csv` already stores the GBIF accepted name in `gbif_species` for these three, so its counts are internally consistent. The risk is everywhere else: a dashboard, an export or a model label that uses `target` or the IUCN name will silently miss or duplicate records. The audit's first recommendation is therefore structural, not cosmetic: **one key, one alias table**.

## 2. Conservation and legal status

All twenty targets are protected in India, but at two different schedule levels, and global status does not track legal status. Five targets are globally Least Concern yet sit in Schedule I.

| Common name | Accepted name (GBIF) | IUCN (global) | CITES | WPA 2022 schedule |
| --- | --- | --- | --- | --- |
| Asian elephant | *Elephas maximus* | Endangered | I | I |
| Tiger | *Panthera tigris* | Endangered | I | I |
| Leopard | *Panthera pardus* | Vulnerable | I | I |
| Wild boar | *Sus scrofa* | Least Concern | not listed | **II** |
| Lion-tailed macaque | *Macaca silenus* | Endangered | I | I |
| Nilgiri tahr | *Hemitragus hylocrius* | Endangered | not listed | I |
| Malabar grey hornbill | *Ocyceros griseus* | Vulnerable | not listed | I |
| Great hornbill | *Buceros bicornis* | Vulnerable | I | I |
| Small Indian civet | *Viverricula indica* | Least Concern | III | I |
| Stripe-necked mongoose | *Herpestes vitticollis* | Least Concern | III | I |
| Leopard cat | *Prionailurus bengalensis* | Least Concern | II | I |
| Nilgiri marten | *Martes gwatkinsii* | Vulnerable | III | I |
| Brown palm civet | *Paradoxurus jerdoni* | Least Concern | III | I |
| Indian giant squirrel | *Ratufa indica* | Least Concern | II | I |
| Gaur | *Bos gaurus* | Vulnerable | I | I |
| Dhole | *Cuon alpinus* | Endangered | II | I |
| Sloth bear | *Melursus ursinus* | Vulnerable | I | I |
| Sambar | *Rusa unicolor* | Vulnerable | not listed | I |
| Chital | *Axis axis* | Least Concern | not listed | **II** |
| Nilgiri langur | *Semnopithecus johnii* | Vulnerable | not listed | I |

Summary: IUCN — 5 Endangered, 8 Vulnerable, 7 Least Concern. CITES — 7 Appendix I, 3 Appendix II, 4 Appendix III, 6 not listed. WPA 2022 — 18 Schedule I, 2 Schedule II.

### The 2022 schedule change is the trap

The Wild Life (Protection) Amendment Act 2022 replaced Schedules I–VI with Schedules I–III, effective 1 April 2023. Older references and scraped lists still describe sambar, chital and wild boar as "Schedule III" or "vermin". Under the current text, **sambar is Schedule I**, **chital is Schedule II**, and **wild boar is Schedule II** (the Andaman subspecies alone is Schedule I). A species encyclopedia or report that copies a pre-2023 schedule will understate protection for sambar and misstate the others. Any curated status list must cite the 2022 schedules and the 1 April 2023 commencement.

## 3. What this changes downstream

- **Phase 3 counts.** Keep the GBIF key and expose the synonym map so a reader can reconcile KBA/WCS/SWG labels that use *Nilgiritragus*, *Urva* or *Bos gaurus*.
- **Phase 6 labels.** A model label is a display name, not a key. Map every label through the alias table before it reaches a record, and never auto-report a taxon whose accepted name is unresolved.
- **Species encyclopedia.** Show IUCN category with its assessment source, CITES appendix marked "verify", and the WPA 2022 schedule with the 1 April 2023 date. Do not show a global "Least Concern" without saying the animal is still Schedule I in India.
- **Alerts and reports.** The schedule level affects which species a response may treat as high priority and which data may be shared or transported; it should come from the keyed record, not from prose.

## 4. Method and reproduction

[species_audit.py](assets/phase-3/species_audit.py) reads `coverage.csv`, calls the GBIF species API for the accepted name, then queries Wikidata for IUCN status (P141), CITES appendix (P7603) and the Species+ identifier (P2040), and writes [species-audit.csv](assets/phase-3/species-audit.csv). The WPA column is transcribed from the India Code schedule files and cannot be fetched programmatically.

```sh
cd docs/research/assets/phase-3
python3 species_audit.py          # rewrite from live GBIF + Wikidata
python3 species_audit.py --check  # report drift against the committed snapshot; exit 1 on drift
```

The script asserts 20 rows and a schedule for every row. Because GBIF and Wikidata change, the committed CSV is a dated snapshot; `--check` is the way to detect drift rather than trusting a stale file. Sources and reuse terms are in [audit-sources.csv](assets/phase-3/audit-sources.csv).

## 5. What this audit cannot establish

- **IUCN categories are compiled, not pulled from IUCN directly.** The Red List API returned HTTP 403 to scripts, so categories come from the assessments cited in Wikidata. They should be re-checked against the Red List before publication.
- **CITES values are secondary.** They come from Wikidata P7603 with a Species+ identifier for verification; they are orientation, not a legal determination. Confirm against the current CITES Appendices or Species+ before any permit or cross-border data or specimen movement.
- **The legal schedule is current as transcribed, not as interpreted.** The 2022 schedules were read from the consolidated Act; later amendments, notifications and Kerala instructions could change application. This is not legal advice.
- **No Kerala-specific status.** Global IUCN categories can differ from regional threat; the audit says nothing about local abundance or trend.
- **Vernacular names are unaudited.** The Malayalam names the encyclopedia needs were not verified here and remain a separate gap.

## 6. Decision, restated

Key every BioTrack species record on the GBIF accepted taxon key; carry synonyms (*Nilgiritragus*/*Hemitragus*, *Urva*/*Herpestes*, *Bos gaurus*/*B. frontalis*) in an alias table; display IUCN, CITES (marked verify) and the 2022 WPA schedule from that keyed record. This would be overturned if a Kerala Forest Department instruction or a newer amendment adopts a different taxonomy or schedule, or if a Red List re-assessment moves a target's category.

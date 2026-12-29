# BioTrack research documentation standard

This page fixes how research documents are written, named and linked so that a new reader can find the decision, the evidence and the limits without hunting. Apply it to every new study and to edits of existing ones. [AGENTS.md](../../AGENTS.md) holds the required research policy; this page holds the documentation conventions that implement it.

## 1. What a phase contains

A phase normally has three documents plus a data folder:

| Role | Purpose | Example |
| --- | --- | --- |
| Study | States the decision first, then argues it | [phase-9-alerts.md](phase-9-alerts.md) |
| Evidence | Sources, methods, reproduction and reuse terms | [phase-9-methods.md](phase-9-methods.md) |
| Protocol or trial | The proposed field test, not a result | [phase-9-protocol.md](phase-9-protocol.md) |
| Data | CSVs, charts and scripts under `assets/phase-N/` | `assets/phase-9/` |

The third document's suffix varies with what the phase needs: `protocol`, `trial`, `benchmark`, `pilot` or `acquisition`. They are the same role. The [index](README.md) treats them as equivalent, so a reader never has to remember which word a phase chose.

Legacy filenames that do not follow this pattern are kept because renaming would break many cross-references. Do not rename them silently; record any rename in the [index](README.md).

## 2. Required structure of a study

1. `# Phase N · Title` as the single H1.
2. A companion-links line naming the study's evidence and protocol, so every page is navigable in both directions.
3. A decision paragraph that begins `**Decision** — ` and states the decision in one sentence before any argument.
4. A limits statement inside the first paragraphs: what was not tested, not measured or not available. Use plain words ("No component was tested"), not implication.
5. Body sections with short headings, tables where comparison dominates, and links to sources and assets.
6. An ending that restates the decision and states what evidence would overturn it.

## 3. Required structure of an evidence file

- **Scope:** what was searched, when, and what this pass adds over earlier phases.
- **What each source establishes, and its limit:** a table, because a source that is useful and one that is misleading often look alike in a citation list.
- **Reproduction:** exact commands and the input digests needed to regenerate any calculation, run from a scratch directory.
- **Reuse terms:** record the licence or restriction per source; never redistribute restricted material.
- **What this evidence cannot establish:** the remaining gaps.

## 4. Required structure of a protocol or trial

- A first line making clear the procedure is **proposed**, not executed.
- Roles and their independence requirements.
- Steps in order, with what is recorded at each step.
- Acceptance measures with explicit numerators and denominators.
- Stop and rollback conditions.
- A note that real recipients, coordinates and footage stay out of public artifacts.

## 5. Writing rules

- **Decision first, argument second.** A reader who stops after the first paragraph should still know what was decided and why it is provisional.
- **Separate the four kinds of statement.** Prior findings, newly verified evidence, proposals and measured BioTrack results must be distinguishable. Never let a proposal read like a result.
- **Name the denominator and the interval.** A rate, recall or miss figure without its denominator and uncertainty is not evidence.
- **Call provisional thresholds provisional.** If a number is a placeholder, say so.
- **Cite with a link and a reuse note.** Prefer primary standards and peer-reviewed sources. If redistribution is restricted, summarise and link.
- **No secrets, no sensitive locations, no personal data** in files, logs, CSVs or embedded metadata.
- **Assets earn their place.** Add a chart or dataset only when it adds clarity; store it under `assets/phase-N/`, embed it with a caption that says what it shows, and ship the data or calculation that produced it.

## 6. Machine-readable assets

- CSV files carry a header row and the same field count on every row. Quote any field that contains a comma.
- Scripts are dependency-free where practical, write to the working directory, assert their own invariants, and are reproducible from committed inputs.
- A reader should be able to regenerate every committed table or chart and compare it byte-for-byte.

## 7. When a phase is added or changed

Update all four places in the same commit:

1. the study, evidence and protocol files;
2. the [index table](README.md);
3. the phase section in [EVIDENCE.md](EVIDENCE.md);
4. the evidence state and any remaining need in [STATUS.md](STATUS.md).

An unreferenced document or asset is a defect. The [status register](STATUS.md) is the place to record what still needs research, not the prose of a study.

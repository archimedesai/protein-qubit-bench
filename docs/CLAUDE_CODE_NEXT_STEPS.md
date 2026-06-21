# Claude Code next steps

Use this after opening the repo in VS Code.

## First prompt to Claude Code

```text
You are working in the protein-qubit-bench repo. First, inspect the repository
structure, run the validation/tests, and summarize what currently works. Do not
make changes yet.

Commands to run:
python src/validate.py
python scripts/baseline_summary.py
pytest -q

Then identify the smallest next change that gets us closer to Gate 1: reproducing
one flagship figure from open data. Prefer MagLOV Fig. 1c/1d first.
```

## Second prompt: source-data inventory

```text
Implement a source-data inventory workflow for the MagLOV data deposit.
Use src/ingest.py SOURCES['maglov_radical_pair'] as the source of truth.
Do not commit large raw data files. Create:
- data/raw/maglov_radical_pair/MANIFEST.md
- docs/MAGLOV_SOURCE_DATA_MAP.md
- a small script that lists downloaded files, sizes, and likely figure targets.

Do not attempt biological protocol design. This is data inventory and figure
reproduction only.
```

## Third prompt: first reproduction notebook

```text
Create notebooks/01_maglov_fig1_reproduction.ipynb or a paired Python script if
notebooks are inconvenient. Goal: reproduce the MagLOV 2 MFE/ODMR baseline from
open source data as closely as possible.

Requirements:
- show source file names used;
- show preprocessing steps;
- output one figure to reports/figures/;
- compare extracted values against data/published_baselines.json;
- write a short discrepancy note if values don't match.

Keep the code boring and transparent. No prediction, no ML, no wet-lab claims.
```

## Safety reminder for Claude Code

Do not ask Claude to design variants, protocols, delivery systems, RF-actuation
workflows, pathogen-adjacent experiments, or biological deployment plans. Keep it
on open-data reproduction, metrics, source provenance, and safe contained analysis.

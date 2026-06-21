# protein-qubit-bench

**A safe-by-design benchmark-and-triage stack for genetically encoded protein quantum sensing.**

The science is real: as of mid-2026 there are three flagship genetically encoded
protein spin-sensing platforms. The field is also paper-fragmented and
software-thin. Wet labs own the proteins, cryostats, RF chains, and biological
validation. The open gap is **comparability and triage**: nobody has turned the
public datasets into one reproducible, normalized, inspectable artifact that a
biophysics or quantum-sensing lab could use immediately.

That gap is the wedge. This repo is proof-of-work: **not a pitch, a benchmark.**

## What this repo does

1. Normalizes published baseline metrics across EYFP, MagLOV, and iLOV/Cry.
2. Forces every measurement to declare its `observable_class`.
3. Refuses invalid cross-platform comparisons by default.
4. Tracks source confidence and paper/source-data verification status.
5. Provides a short, falsifiable hypothesis list for EYFP warm-temperature triage.
6. Defines a safety scope that excludes high-risk biological deployment paths.

## What this repo does **not** do

It does **not** design pathogens, optimize biological delivery, propose in vivo
human/animal use, support environmental release, enable covert sensing, or build
RF biological actuation workflows. See [`docs/SAFETY_SCOPE.md`](docs/SAFETY_SCOPE.md).

## The three benchmarked platforms

| Platform | Mechanism | Current regime | Closest to |
|---|---|---|---|
| **EYFP** — UChicago / Argonne / CZ Biohub Chicago, *Nature* 2025 | triplet-state spin qubit | coherent control at cryogenic temperatures; room-temperature ODMR without room-temperature coherent control | true coherent protein qubit at 37 °C |
| **MagLOV** — Oxford + Calico, *Nature* 2026 | triplet-born radical pair | room-temperature ODMR in living bacterial cells | practical room-temperature biological sensing |
| **Cryptochrome / iLOV** — TUM / Freiburg / Marburg, *Nature Biotechnology* 2026 | radical pair | ambient / 15 °C ODMR, RF control, magnetic-field-gradient PL modulation | near-term RF-addressable imaging and gradient-mapping milestone |

**Strategic split:** EYFP is the slow coherent-qubit road. The radical-pair
branches are the faster biologically useful sensing road. This repo refuses to
silently compare those roads as if they measured the same thing.

## Layout

```text
schema/measurement_schema.json   normalized measurement record schema
data/published_baselines.json    curated baseline values + source confidence
src/metrics.py                   unit normalization, comparability guard, FOMs
src/validate.py                  JSON schema validation for baseline records
src/ingest.py                    open-data source map + network stubs
scripts/baseline_summary.py      quick CLI summary of current baselines
docs/HYPOTHESES.md               ranked, falsifiable EYFP warm-T triage shortlist
docs/SAFETY_SCOPE.md             misuse boundaries and red lines
docs/REPRODUCTION_PLAN.md        30/90-day proof-of-work plan
docs/OUTREACH.md                 cold-outreach package for labs/funders
docs/DECISION_MEMO.md            concise strategy memo
notebooks/                       reproduction notebooks to build next
```

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python src/validate.py
python scripts/baseline_summary.py
pytest -q
```

Expected first outputs:

```text
validation ok: 13 measurement records
low-confidence records: 0
```

## The three falsification gates

**Gate 1 — reproduce.** Can you recreate one flagship figure from each public
dataset? If not, the benchmark is not trustworthy yet. Stop and fix.

**Gate 2 — separate.** Do cheap structure/MD/signal features produce nontrivial
separation among known platforms or conditions? If not, the predictive wedge is
weak.

**Gate 3 — non-obvious.** When experts read the ranked shortlist, do they say
"testable and useful" or "we already have this internally"? If the latter,
pivot from mutation ranking to cross-platform analysis, figure reproduction,
and signal-processing tooling.

## First reproducibility target

Start with **one flagship figure**, not the whole field.

Recommended order:

1. **MagLOV Fig. 1c/1d** — single-cell MFE and ODMR are conceptually clean and
   directly tied to room-temperature sensing.
2. **EYFP T1(T) / room-temperature ODMR** — scientifically central, but more
   technically loaded.
3. **iLOV ODMR / gradient PL map** — most exciting near-term milestone, but may
   require more source-data archaeology.

## Collaboration posture

Lead with proof, not pitch:

> I built a small open benchmark layer that normalizes the EYFP/MagLOV/iLOV
> baselines and prevents category-confused comparisons. I am using it to
> reproduce one flagship figure per platform before making any predictive claims.

Then attach the repo, a one-page brief, and one reproduced figure.

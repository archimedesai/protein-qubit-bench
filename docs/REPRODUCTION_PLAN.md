# Reproduction and proof-of-work plan

## Objective

Turn the repo from a smart scaffold into a credible artifact by reproducing one
flagship result from the open data for each platform.

## 30-day plan

### Week 1 — source resolution and data inventory

- Confirm all paper DOIs and data/code deposits.
- Download open data into `data/raw/<platform_id>/`.
- Record file manifests and licenses.
- Identify the exact file(s) needed for one flagship figure per platform.

### Week 2 — first clean reproduction: MagLOV

Target: MagLOV single-cell MFE / ODMR baseline.

Why first: room-temperature, biologically useful, and the values are explicitly
reported in the main text.

Deliverables:

- `notebooks/01_maglov_fig1_reproduction.ipynb`
- one exported figure in `reports/figures/`
- short note: what preprocessing was required and what was ambiguous.

### Week 3 — EYFP central bottleneck reproduction

Target: EYFP temperature-dependent T1 or room-temperature ODMR/sensitivity.

Deliverables:

- `notebooks/02_eyfp_temperature_bottleneck.ipynb`
- extracted T1(T) table if source data permit;
- fit check for `1/T1 = A*T + B*T^7` if enough data points are available.

### Week 4 — iLOV / cryptochrome open-assets reproduction

Target: iLOV ODMR contrast or magnetic-field-gradient PL mapping.

Deliverables:

- `notebooks/03_ilov_gradient_or_odmr.ipynb`
- source-data map;
- note on whether QuPyt helps analysis, acquisition, or both.

## 90-day plan

### Track A — benchmark reliability

- Convert reproduced figure pipelines into scripts.
- Add CI validation for schema + baseline table.
- Add provenance fields: file name, figure number, data column, extraction method.
- Add a table of all claims that are paper-verified versus source-data-verified.

### Track B — cheap triage features

Build feature extractors that do **not** require wet-lab access:

- pocket RMSF / flexibility proxies from structure or MD;
- chromophore/cofactor local contact counts;
- H-bond occupancy proxies;
- solvent-accessibility near chromophore/cofactor;
- low-frequency normal-mode proxies if feasible;
- readout / contrast / linewidth / temperature metadata features.

### Track C — collaboration package

- One-page repo brief.
- One reproduced figure.
- One ranked falsifiable hypothesis table.
- One safety-scope statement.
- Three tailored emails: EYFP, MagLOV, iLOV/Cry.

## Do not do first

- Do not start with wet-lab mutation proposals.
- Do not claim predictive power before reproducing figures.
- Do not merge EYFP coherence and radical-pair MFE into a single leaderboard.
- Do not build RF-actuation demos.
- Do not pitch disease diagnosis.
- Do not chase a startup deck before the first reproduced figure.

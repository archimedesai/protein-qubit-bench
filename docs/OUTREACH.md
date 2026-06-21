# Cold-outreach package

## Outreach rule

Lead with proof, not pitch. The first email should make it effortless for a lab
to understand what you built, what you did **not** claim, and what small response
you want.

## One-line positioning

> I built a small open benchmark layer for genetically encoded protein quantum
> sensors that normalizes EYFP/MagLOV/iLOV measurements and prevents invalid
> cross-platform comparisons; I am now reproducing one flagship figure per
> platform before making predictive claims.

## Email 1 — EYFP / coherent protein-qubit lab

Subject: Open benchmark layer for EYFP protein-qubit warm-T triage

Hello Dr. [Name],

I am building a small open benchmark-and-triage repo around genetically encoded
protein quantum sensors. The first version normalizes published EYFP, MagLOV,
and iLOV/Cry baselines, explicitly separates triplet-qubit observables from
radical-pair observables, and refuses category-confused comparisons such as EYFP
T2 versus MagLOV MFE.

For EYFP specifically, I am using the repo to reproduce the temperature-dependent
T1 / room-temperature ODMR baseline before making any mutation or protein-design
claims. The goal is to identify whether a useful open software layer could help
with warm-temperature triage: source-data reproduction, metric normalization,
and eventually structure/MD-derived prioritization features.

I am not doing wet-lab work, pathogen work, delivery optimization, or RF
biological actuation. The current scope is open-data reproducibility and safe
contained analysis.

Would a short repo link plus one reproduced figure be useful for feedback once
Gate 1 is complete?

Best,
[Name]

## Email 2 — MagLOV / room-temperature protein-sensor lab

Subject: Reproducing MagLOV single-cell ODMR/MFE as an open benchmark

Hello Dr. [Name],

I am building an open benchmark layer for genetically encoded protein quantum
sensing. The current repo normalizes EYFP, MagLOV, and iLOV/Cry baselines while
keeping the physics categories separate, so radical-pair MFE/ODMR is not mixed
with EYFP coherent-qubit T2/T1.

My first target is reproducing the MagLOV single-cell MFE and ODMR figures from
open data, because that appears to be the fastest route to a biologically useful
room-temperature sensor benchmark.

The hoped-for contribution is modest but practical: a reproducible analysis
stack, normalized measurements, and a clean comparison layer that other groups
could inspect or reuse.

Would you be open to a brief technical sanity check after I reproduce the first
figure?

Best,
[Name]

## Email 3 — iLOV / cryptochrome / QuPyt lab

Subject: Open-data reproduction of iLOV ODMR / gradient PL benchmarks

Hello Dr. [Name],

I am building a small open benchmark repo for genetically encoded protein quantum
sensing. The repo maps published baselines across EYFP, MagLOV, and iLOV/Cry,
keeps observable classes separate, and tracks source-data provenance.

For the iLOV/Cry branch, I am especially interested in reproducing the ambient
ODMR and magnetic-gradient photoluminescence results using the Zenodo source data
and understanding where QuPyt fits into the acquisition/analysis stack.

The current project scope is safe-by-design: open-data reproduction, contained
analysis, no pathogen work, no delivery optimization, and no RF biological
actuation workflows.

Would a small reproduction notebook and source-data map be useful to share for
feedback?

Best,
[Name]

## Attachments / links to include after Gate 1

- GitHub repo
- one-page benchmark brief
- one reproduced figure
- `docs/SAFETY_SCOPE.md`
- `docs/HYPOTHESES.md`

# Source notes

This file records the source map used by the curated baseline file. It is not a
substitute for reproducing the figures from source data.

## EYFP triplet-state spin qubit

- Paper: Feder et al., **A fluorescent-protein spin qubit**, *Nature* 645, 73–79 (2025)
- DOI: `10.1038/s41586-025-09417-w`
- Data/code: `https://doi.org/10.5281/zenodo.15708665`
- Source notes:
  - The article states that the data and analysis code are available via Zenodo.
  - The abstract reports room-temperature ODMR in bacterial cells with contrast up to 8%.
  - The paper reports room-temperature DC field sensitivity of 2.7 mT Hz^-1/2 for the detected EYFP ensemble.

## MagLOV radical-pair protein sensor

- Paper: Abrahams et al., **Quantum spin resonance in engineered proteins for multimodal sensing**, *Nature* 649, 1172–1179 (2026)
- DOI: `10.1038/s41586-025-09971-3`
- Data/code: `https://doi.org/10.25446/oxford.30344995`
- ENA: `PRJEB83586`
- Source notes:
  - The paper reports room-temperature ODMR in living bacterial cells at single-cell SNR.
  - MagLOV 2 has about -50% MFE in the single-cell example; the sign indicates a fluorescence drop under the field condition. The metrics helper uses magnitude for ranking.
  - Single-cell ODMR contrast is about 10%.

## Cryptochrome / iLOV flavoprotein radical-pair system

- Paper: Meng et al., **Optically detected and radio wave-controlled spin chemistry in flavoproteins**, *Nature Biotechnology* (2026)
- DOI: `10.1038/s41587-026-03158-5`
- Data: `https://doi.org/10.5281/zenodo.19829558`
- QuPyt: `https://github.com/KarDB/QuPyt`
- Source notes:
  - The paper reports iLOV MFE of about 30%.
  - The paper reports iLOV ODMR contrast nearly 50% after optimization.
  - Methods state samples were kept at 15 °C during the ODMR experiments; curated records therefore use 288 K rather than generic room temperature.
  - The paper explicitly points toward RF-based control of biological processes. This repo treats that as a safety boundary, not as a product direction.

# Notebooks to build next

Do not start with prediction. Start with reproduction.

Recommended order:

1. `01_maglov_fig1_reproduction.ipynb`
   - reproduce MagLOV 2 single-cell MFE and/or ODMR from the Oxford data deposit.
   - export one clean figure to `reports/figures/`.

2. `02_eyfp_temperature_bottleneck.ipynb`
   - reproduce EYFP T1 temperature dependence, room-temperature ODMR, or DC sensitivity from Zenodo.
   - explicitly separate cryogenic coherent control from room-temperature ODMR.

3. `03_ilov_gradient_pl.ipynb`
   - reproduce iLOV ODMR or magnetic-gradient PL mapping from Zenodo.
   - document what QuPyt contributes to acquisition versus analysis.

Each notebook should end with:

- source files used;
- preprocessing steps;
- figure reproduced;
- discrepancies from paper;
- what this enables next.

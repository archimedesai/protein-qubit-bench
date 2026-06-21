# Changelog

## 2026-06-21 upgrade

- Removed accidental brace-expansion directory.
- Resolved core paper/data metadata:
  - EYFP Zenodo data/code DOI: `10.5281/zenodo.15708665`
  - MagLOV DOI: `10.1038/s41586-025-09971-3`
  - MagLOV data/code DOI: `10.25446/oxford.30344995`
  - MagLOV ENA accession: `PRJEB83586`
  - iLOV/Cry DOI: `10.1038/s41587-026-03158-5`
  - iLOV/Cry Zenodo data DOI: `10.5281/zenodo.19829558`
  - QuPyt GitHub: `https://github.com/KarDB/QuPyt`
- Added source URLs and source locators to baseline records.
- Changed MagLOV MFE to signed `-50%` while ranking by magnitude.
- Changed iLOV records to 288 K because the paper Methods report 15 °C sample control for ODMR experiments.
- Added safety scope and red-line exclusions.
- Added decision memo, reproduction plan, outreach templates, source notes, and Claude Code next-step prompts.
- Expanded metrics helpers and added validation/tests.
- Confirmed `python src/validate.py`, `python scripts/baseline_summary.py`, and `pytest -q` pass locally.

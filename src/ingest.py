"""
ingest.py — source map and download stubs for open protein quantum-sensing data.

NETWORK REQUIRED. This file intentionally avoids hidden magic: each dataset must
be resolved, downloaded, inventoried, and tied to a reproduced figure before the
benchmark makes predictive claims.

Run with internet access on your local machine / VS Code / Claude Code.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any


SOURCES: dict[str, dict[str, Any]] = {
    "eyfp_triplet_qubit": {
        "paper_title": "A fluorescent-protein spin qubit",
        "paper_doi": "10.1038/s41586-025-09417-w",
        "paper_url": "https://www.nature.com/articles/s41586-025-09417-w",
        "data_code_doi": "10.5281/zenodo.15708665",
        "data_code_url": "https://doi.org/10.5281/zenodo.15708665",
        "flagship_figure_to_reproduce": "T1(T) temperature dependence fit or room-temperature ODMR/DC sensitivity",
        "why_first_or_later": "Central for true coherent protein-qubit path, but more technically loaded than MagLOV.",
    },
    "maglov_radical_pair": {
        "paper_title": "Quantum spin resonance in engineered proteins for multimodal sensing",
        "paper_doi": "10.1038/s41586-025-09971-3",
        "paper_url": "https://www.nature.com/articles/s41586-025-09971-3",
        "data_code_doi": "10.25446/oxford.30344995",
        "data_code_url": "https://doi.org/10.25446/oxford.30344995",
        "ena_accession": "PRJEB83586",
        "flagship_figure_to_reproduce": "Fig. 1c/1d: MagLOV 2 single-cell MFE (~50%) and ODMR (~10%)",
        "why_first_or_later": "Best first reproduction target: room-temperature, biological, and directly tied to near-term sensing.",
    },
    "flavoprotein_cry_ilov": {
        "paper_title": "Optically detected and radio wave-controlled spin chemistry in flavoproteins",
        "paper_doi": "10.1038/s41587-026-03158-5",
        "paper_url": "https://www.nature.com/articles/s41587-026-03158-5",
        "data_doi": "10.5281/zenodo.19829558",
        "data_url": "https://doi.org/10.5281/zenodo.19829558",
        "qupyt_github": "https://github.com/KarDB/QuPyt",
        "flagship_figure_to_reproduce": "iLOV ODMR nearly 50% or Fig. 3 magnetic-field-gradient PL mapping",
        "why_first_or_later": "Most exciting instrumentation/open-code branch, but likely more source-data archaeology.",
    },
}


def raw_dir(repo_root: str | Path, platform_id: str) -> Path:
    path = Path(repo_root) / "data" / "raw" / platform_id
    path.mkdir(parents=True, exist_ok=True)
    return path


def print_sources() -> None:
    for pid, source in SOURCES.items():
        print(f"\n[{pid}]")
        for key, value in source.items():
            print(f"  {key}: {value}")


def fetch(platform_id: str) -> None:
    """
    Placeholder for local implementation.

    Recommended implementation:
    - use requests to resolve DOI landing pages;
    - save metadata JSON to data/raw/<platform_id>/metadata.json;
    - download source-data archives without committing large raw files;
    - create a MANIFEST.md with filenames, sizes, and provenance.
    """
    if platform_id not in SOURCES:
        raise KeyError(f"Unknown platform_id {platform_id!r}. Options: {sorted(SOURCES)}")
    raise NotImplementedError(
        "Network download not implemented yet. Use SOURCES to download manually, "
        "then build the first reproduction notebook."
    )


if __name__ == "__main__":
    print_sources()

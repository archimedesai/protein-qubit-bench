from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parents[1] / "src"))

from metrics import (
    IncomparableObservables,
    Record,
    assert_comparable,
    coherence_figure_of_merit,
    contrast_figure_of_merit,
    load_records,
    to_microseconds,
)


def test_time_normalization():
    assert to_microseconds(140, "ns") == 0.14
    assert to_microseconds(16, "us") == 16


def test_guard_blocks_cross_class_compare():
    try:
        assert_comparable("coherence_time", "magnetic_field_effect")
    except IncomparableObservables:
        return
    raise AssertionError("comparability guard failed")


def test_contrast_magnitude_handles_signed_mfe():
    rec = Record("maglov", "magnetic_field_effect", "MFE", -50, "percent", 298, "high")
    assert contrast_figure_of_merit(rec) == 50


def test_baselines_load():
    root = Path(__file__).resolve().parents[1]
    records = load_records(root / "data" / "published_baselines.json")
    assert len(records) >= 10
    assert any(r.platform_id == "eyfp_triplet_qubit" for r in records)


def test_coherence_fom_penalizes_cold_operation():
    cold = Record("eyfp", "coherence_time", "T2", 16, "us", 80, "high")
    warm = Record("hyp", "coherence_time", "T2", 16, "us", 310, "high")
    assert coherence_figure_of_merit(cold) < coherence_figure_of_merit(warm)

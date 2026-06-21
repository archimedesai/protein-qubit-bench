"""
metrics.py — normalization + comparability layer for protein quantum sensing.

The field's weak spot is comparability. Different papers define contrast
slightly differently, report different observables, and operate in different
physical regimes. This module:

1. normalizes common units,
2. flattens platform-level JSON into measurement records,
3. refuses category-confused comparisons,
4. computes small, explicit figures of merit within observable classes.

Pure Python except for optional pandas convenience helpers.
"""

from __future__ import annotations

from dataclasses import dataclass
import json
from pathlib import Path
from typing import Any, Iterable, Optional


# ---- canonical units --------------------------------------------------------

_TIME_TO_US = {"ns": 1e-3, "us": 1.0, "µs": 1.0, "μs": 1.0, "ms": 1e3, "s": 1e6}
_FIELD_SENS_TO_MT = {
    "mT/sqrtHz": 1.0,
    "mT/√Hz": 1.0,
    "uT/sqrtHz": 1e-3,
    "µT/sqrtHz": 1e-3,
    "μT/sqrtHz": 1e-3,
    "nT/sqrtHz": 1e-6,
    "pT/sqrtHz": 1e-9,
}
_PERCENT_UNITS = {"percent", "%"}


def to_microseconds(value: float, unit: str) -> float:
    """Normalize any time observable to microseconds."""
    if unit not in _TIME_TO_US:
        raise ValueError(f"Unknown time unit: {unit!r}")
    return value * _TIME_TO_US[unit]


def to_mT_per_sqrtHz(value: float, unit: str) -> float:
    """Normalize magnetic-field sensitivity to mT/sqrtHz."""
    if unit not in _FIELD_SENS_TO_MT:
        raise ValueError(f"Unknown field sensitivity unit: {unit!r}")
    return value * _FIELD_SENS_TO_MT[unit]


def percent_magnitude(value: float, unit: Optional[str]) -> float:
    """Return a contrast/MFE magnitude in percent, preserving source sign elsewhere."""
    if unit not in _PERCENT_UNITS:
        raise ValueError(f"Expected percent-like unit, got {unit!r}")
    return abs(float(value))


# ---- comparability guard ----------------------------------------------------

_COMPARABLE_WITHIN = {
    "coherence_time",
    "relaxation_time",
    "odmr_contrast",
    "magnetic_field_effect",
    "field_sensitivity",
    "spin_contrast",
    "linewidth",
    "rate_constant",
}


class IncomparableObservables(Exception):
    """Raised when code tries to compare different physical observables."""


def assert_comparable(class_a: str, class_b: str) -> None:
    """Raise unless two observable classes can be directly compared."""
    if class_a != class_b:
        raise IncomparableObservables(
            f"Refusing to compare {class_a!r} with {class_b!r}. These are "
            "different physical observables. A triplet-qubit coherence time is "
            "not a radical-pair magnetic-field effect. Declare an explicit "
            "model if you want a cross-class relationship."
        )
    if class_a not in _COMPARABLE_WITHIN:
        raise IncomparableObservables(f"Observable class {class_a!r} has no direct comparator.")


# ---- record model -----------------------------------------------------------

@dataclass(frozen=True)
class Record:
    platform_id: str
    observable_class: str
    name: str
    value: Any = None
    unit: Optional[str] = None
    temperature_K: Optional[float] = None
    confidence: str = "verify_against_paper"
    sample: str = ""
    field_mT: Optional[float] = None
    uncertainty: Optional[float] = None
    pulses: Optional[int] = None
    readout_method: Optional[str] = None
    source_doi: Optional[str] = None
    source_locator: Optional[str] = None
    notes: Optional[str] = None

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Record":
        allowed = {f.name for f in cls.__dataclass_fields__.values()}  # type: ignore[attr-defined]
        return cls(**{k: v for k, v in data.items() if k in allowed})


def flatten_baselines(baseline_json: dict[str, Any]) -> list[dict[str, Any]]:
    """Flatten platform-level baseline JSON into measurement records."""
    out: list[dict[str, Any]] = []
    for platform in baseline_json.get("platforms", []):
        platform_id = platform["id"]
        source_doi = platform.get("doi")
        readout_method = platform.get("readout", {}).get("method")
        for measurement in platform.get("measurements", []):
            rec = dict(measurement)
            rec.setdefault("platform_id", platform_id)
            rec.setdefault("source_doi", source_doi)
            rec.setdefault("readout_method", readout_method)
            out.append(rec)
    return out


def load_records(path: str | Path = "data/published_baselines.json") -> list[Record]:
    path = Path(path)
    baseline_json = json.loads(path.read_text())
    return [Record.from_dict(r) for r in flatten_baselines(baseline_json)]


# ---- figures of merit -------------------------------------------------------

def coherence_figure_of_merit(rec: Record, target_K: float = 310.0) -> float:
    """
    A transparent, intentionally simple coherence/relaxation FOM.

    It normalizes time to microseconds and penalizes cryogenic operation, so a
    16 µs T2 at 80 K does not silently outrank a shorter warm-temperature result.
    This is a ranking heuristic, not a physics law.
    """
    if rec.observable_class not in {"coherence_time", "relaxation_time"}:
        raise IncomparableObservables(f"{rec.name} is not a coherence/relaxation time.")
    if not isinstance(rec.value, (int, float)):
        raise ValueError(f"Numeric value required for {rec.name}.")
    t_us = to_microseconds(float(rec.value), rec.unit or "us")
    if rec.temperature_K is None:
        return t_us
    proximity = max(0.05, min(1.0, float(rec.temperature_K) / target_K))
    return t_us * proximity


def contrast_figure_of_merit(rec: Record) -> float:
    """Magnitude of ODMR contrast / MFE / spin contrast in percent."""
    if rec.observable_class not in {"odmr_contrast", "magnetic_field_effect", "spin_contrast"}:
        raise IncomparableObservables(f"{rec.name} is not a contrast-like record.")
    if not isinstance(rec.value, (int, float)):
        raise ValueError(f"Numeric value required for {rec.name}.")
    return percent_magnitude(float(rec.value), rec.unit)


def field_sensitivity_fom(rec: Record) -> float:
    """Normalize field sensitivity to mT/sqrtHz. Lower is better."""
    if rec.observable_class != "field_sensitivity":
        raise IncomparableObservables(f"{rec.name} is not a field-sensitivity record.")
    if not isinstance(rec.value, (int, float)):
        raise ValueError(f"Numeric value required for {rec.name}.")
    return to_mT_per_sqrtHz(float(rec.value), rec.unit or "mT/sqrtHz")


def compare_records(records: Iterable[Record], observable_class: str, *, descending: bool = True) -> list[tuple[Record, float]]:
    """Compare records within one observable class using the appropriate FOM."""
    selected = [r for r in records if r.observable_class == observable_class]
    if observable_class in {"coherence_time", "relaxation_time"}:
        scored = [(r, coherence_figure_of_merit(r)) for r in selected]
        reverse = descending
    elif observable_class in {"odmr_contrast", "magnetic_field_effect", "spin_contrast"}:
        scored = [(r, contrast_figure_of_merit(r)) for r in selected]
        reverse = descending
    elif observable_class == "field_sensitivity":
        scored = [(r, field_sensitivity_fom(r)) for r in selected]
        reverse = False  # lower sensitivity number is better
    else:
        raise IncomparableObservables(f"No FOM implemented for {observable_class!r}.")
    return sorted(scored, key=lambda x: x[1], reverse=reverse)


def flag_low_confidence(records: Iterable[Record]) -> list[Record]:
    """Return records that must be verified against primary paper/SI/source data."""
    return [r for r in records if r.confidence == "verify_against_paper"]


def records_to_dataframe(records: Iterable[Record]):
    """Optional pandas helper for notebooks."""
    import pandas as pd

    return pd.DataFrame([r.__dict__ for r in records])


if __name__ == "__main__":
    repo_root = Path(__file__).resolve().parents[1]
    records = load_records(repo_root / "data" / "published_baselines.json")
    print(f"loaded records: {len(records)}")
    print("low-confidence records:", len(flag_low_confidence(records)))
    print("top contrast-like records by class:")
    for cls in ["odmr_contrast", "magnetic_field_effect"]:
        for rec, score in compare_records(records, cls)[:3]:
            print(f"  {cls:22s} {rec.platform_id:24s} {rec.name:24s} {score:g}%")
    try:
        assert_comparable("coherence_time", "magnetic_field_effect")
    except IncomparableObservables as exc:
        print("guard works:", str(exc).split(". ")[0] + ".")

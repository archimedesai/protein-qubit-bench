"""Print a quick benchmark summary for the current curated baseline file."""

from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parents[1] / "src"))

from metrics import compare_records, flag_low_confidence, load_records


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    records = load_records(root / "data" / "published_baselines.json")
    print(f"records: {len(records)}")
    print(f"low-confidence records: {len(flag_low_confidence(records))}")
    for observable in ["coherence_time", "relaxation_time", "odmr_contrast", "magnetic_field_effect", "field_sensitivity"]:
        rows = compare_records(records, observable) if any(r.observable_class == observable for r in records) else []
        if not rows:
            continue
        print(f"\n[{observable}]")
        for rec, score in rows:
            print(f"{rec.platform_id:24s} {rec.name:28s} score={score:g} raw={rec.value} {rec.unit}")


if __name__ == "__main__":
    main()

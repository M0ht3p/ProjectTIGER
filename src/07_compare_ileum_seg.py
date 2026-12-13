from __future__ import annotations

from pathlib import Path

import pandas as pd

try:
    from config import DATA_PROCESSED_DIR, GEO_ACCESSION, RESULTS_DIR
except ImportError:
    from src.config import DATA_PROCESSED_DIR, GEO_ACCESSION, RESULTS_DIR


def compare_segment_prefixes(
    metadata_df: pd.DataFrame,
    log2_counts_df: pd.DataFrame,
    segment: str = "CD45",
    prefix_a: str = "435-2",
    prefix_b: str = "436-21",
) -> pd.DataFrame:
    """Compare mean log2 expression between two prefixes within a single ileum segment."""
    sub = metadata_df[
        (metadata_df["is_ileum"].astype(bool))
        & (metadata_df["segment"] == segment)
        & (metadata_df["subject_prefix"].isin([prefix_a, prefix_b]))
    ].copy()

    cols_a = [str(x) for x in sub.loc[sub["subject_prefix"] == prefix_a, "ID"] if str(x) in log2_counts_df.columns]
    cols_b = [str(x) for x in sub.loc[sub["subject_prefix"] == prefix_b, "ID"] if str(x) in log2_counts_df.columns]

    if not cols_a or not cols_b:
        raise ValueError(
            f"Missing sample columns for segment='{segment}': "
            f"{prefix_a}={len(cols_a)}, {prefix_b}={len(cols_b)}"
        )

    out = pd.DataFrame({"RTS_ID": log2_counts_df["RTS_ID"]})
    mean_a = log2_counts_df[cols_a].mean(axis=1)
    mean_b = log2_counts_df[cols_b].mean(axis=1)

    out[f"mean_{prefix_a}"] = mean_a
    out[f"mean_{prefix_b}"] = mean_b
    out[f"diff_{prefix_a}_minus_{prefix_b}"] = mean_a - mean_b
    out["abs_diff"] = (mean_a - mean_b).abs()
    return out.sort_values("abs_diff", ascending=False).reset_index(drop=True)


def main() -> None:
    processed_dir = Path(DATA_PROCESSED_DIR)
    results_dir = Path(RESULTS_DIR)
    results_dir.mkdir(parents=True, exist_ok=True)

    meta_path = processed_dir / f"{GEO_ACCESSION}_sample_metadata_geo.csv"
    counts_path = processed_dir / f"{GEO_ACCESSION}_log2_counts.csv"

    meta_df = pd.read_csv(meta_path)
    counts_df = pd.read_csv(counts_path)

    segment = "CD45"
    comparison_df = compare_segment_prefixes(meta_df, counts_df, segment=segment)
    out_path = results_dir / f"{GEO_ACCESSION}_{segment}_435-2_vs_436-21.csv"
    comparison_df.to_csv(out_path, index=False)
    print(f"Saved {len(comparison_df)} rows to {out_path}")


if __name__ == "__main__":
    main()

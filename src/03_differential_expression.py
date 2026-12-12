import numpy as np
import pandas as pd
from config import DATA_PROCESSED_DIR, GEO_ACCESSION, RESULTS_DIR


def main() -> None:
    log_counts_path = DATA_PROCESSED_DIR / f"{GEO_ACCESSION}_log2_counts.csv"
    results_dir = RESULTS_DIR
    results_dir.mkdir(parents=True, exist_ok=True)

    log_df = pd.read_csv(log_counts_path, index_col=0)

    active_df = log_df.loc[log_df.sum(axis=1) > 0]

    sample_order = active_df.sum(axis=0).sort_values()
    mid = len(sample_order) // 2
    low_samples = sample_order.iloc[:mid].index
    high_samples = sample_order.iloc[mid:].index

    mean_low = active_df[low_samples].mean(axis=1)
    mean_high = active_df[high_samples].mean(axis=1)

    summary_df = pd.DataFrame({
        "mean_log2": active_df.mean(axis=1),
        "std_log2": active_df.std(axis=1),
        "mean_high_group": mean_high,
        "mean_low_group": mean_low,
        "log2_diff_high_vs_low": mean_high - mean_low,
    })
    summary_df["abs_log2_diff"] = summary_df["log2_diff_high_vs_low"].abs()
    summary_df = summary_df.sort_values("abs_log2_diff", ascending=False)

    out_path = results_dir / f"{GEO_ACCESSION}_top_probes.csv"
    summary_df.to_csv(out_path)

    print(f"Active probes: {len(active_df)} / {len(log_df)}")
    print(f"Saved ranked probe table: {out_path} {summary_df.shape}")
    print(summary_df.head(5))


if __name__ == "__main__":
    main()

import numpy as np
import pandas as pd
from config import DATA_PROCESSED_DIR, GEO_ACCESSION


def main() -> None:
    meta_path = DATA_PROCESSED_DIR / f"{GEO_ACCESSION}_sample_metadata.csv"
    counts_path = DATA_PROCESSED_DIR / f"{GEO_ACCESSION}_raw_counts.csv"

    meta_df = pd.read_csv(meta_path)
    counts_df = pd.read_csv(counts_path, index_col=0)

    sample_totals = counts_df.sum(axis=0)
    keep_samples = sample_totals[sample_totals > 0].index
    filtered_counts = counts_df[keep_samples]

    log_counts = np.log2(filtered_counts + 1.0)
    out_path = DATA_PROCESSED_DIR / f"{GEO_ACCESSION}_log2_counts.csv"
    log_counts.to_csv(out_path)

    print(f"Metadata rows: {len(meta_df)} | Kept non-empty samples: {len(keep_samples)}")
    print(f"Saved normalized matrix: {out_path} {log_counts.shape}")


if __name__ == "__main__":
    main()

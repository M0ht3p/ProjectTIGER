import matplotlib.pyplot as plt
import pandas as pd
from config import GEO_ACCESSION, RESULTS_DIR


def main() -> None:
    probes_path = RESULTS_DIR / f"{GEO_ACCESSION}_top_probes.csv"
    figures_dir = RESULTS_DIR / "figures"
    figures_dir.mkdir(parents=True, exist_ok=True)

    df = pd.read_csv(probes_path, index_col=0)
    top_n = df.head(15).iloc[::-1]

    fig, ax = plt.subplots(figsize=(8, 6))
    ax.barh(top_n.index.astype(str), top_n["abs_log2_diff"])
    ax.set_xlabel("|log2 difference| (high vs. low sample groups)")
    ax.set_ylabel("RTS_ID")
    ax.set_title(f"{GEO_ACCESSION}: Top 15 Varying Probes")
    plt.tight_layout()
    top_plot_path = figures_dir / f"{GEO_ACCESSION}_top15_probes.png"
    plt.savefig(top_plot_path, dpi=150)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.scatter(df["mean_log2"], df["log2_diff_high_vs_low"], alpha=0.4, s=10)
    ax.axhline(0, linestyle="--", linewidth=1)
    ax.set_xlabel("Mean log2(count + 1)")
    ax.set_ylabel("log2 difference (high vs. low)")
    ax.set_title(f"{GEO_ACCESSION}: Mean vs. Group Difference")
    plt.tight_layout()
    scatter_plot_path = figures_dir / f"{GEO_ACCESSION}_mean_vs_diff.png"
    plt.savefig(scatter_plot_path, dpi=150)
    plt.close(fig)

    print("Saved plots:")
    print(" -", top_plot_path)
    print(" -", scatter_plot_path)


if __name__ == "__main__":
    main()

*Si vous êtes francophone ou parlez français, vous pouvez lire ce guide dans [README.fr.md](README.fr.md)*

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25136498.svg)](https://doi.org/10.5281/zenodo.25136498)    [![License](https://img.shields.io/github/license/M0ht3p/ProjectTIGER)](https://github.com/M0ht3p/ProjectTIGER/blob/main/LICENSE)

# Project TIGER (Transcriptomic & Immune Gut Evaluation Reproducible)

Reproducible Python pipeline exploring transcriptomic and immune gene-expression differences between Crohn's disease and control samples using public datasets.

## Research Question & Dataset
- **Dataset:** GSE315737
- **Question:** Which genes or immune pathways differ significantly between Crohn's disease samples and non-IBD/control samples, and how well do those features separate the groups?

## Repository Structure
* `src/config.py` — Project paths and GEO series accession (`GSE315737`).
* `src/01_download_and_clean.py` — Extracts the raw archive, parses `<Scan_Attributes>`, `<NGS_Processing_Attributes>`, and `<Code_Summary>` (`RTS_ID,Count`), and exports `data/processed/GSE315737_sample_metadata.csv` and `data/processed/GSE315737_raw_counts.csv`.
* `src/02_qc_and_normalize.py` — Performs basic sample QC (filtering empty samples) and computes $\log_2(\text{count} + 1)$ values saved to `data/processed/GSE315737_log2_counts.csv`.
* `src/03_differential_expression.py` — Computes probe-level summary statistics (`mean_log2`, `std_log2`, high- vs. low-expression group comparison) and saves `results/GSE315737_top_probes.csv`.
* `src/04_visualize.py` — Generates summary plots in `results/figures/` (`GSE315737_top15_probes`)
* `src/05_annotate_probes.py` — Maps probe identifiers (`RTS_ID`) against `data/annotations/Hs_R_NGS_WTA_v1.0.pkc` to add gene annotations (`SystematicName`, `Accessions`, etc.) and exports `results/GSE315737_top_probes_annotated.csv`.

## Setup & Usage
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install pandas numpy matplotlib
python src/01_download_and_clean.py
python src/02_qc_and_normalize.py
python src/03_differential_expression.py
python src/04_visualize.py

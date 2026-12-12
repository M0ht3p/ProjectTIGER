# Project TIGER (Transcriptomic & Immune Gut Evaluation Reproducible)

Reproducible Python pipeline exploring transcriptomic and immune gene-expression differences between Crohn's disease and control samples using public datasets.

## Research Question & Dataset
- **Dataset:** GSE315737
- **Question:** Which genes or immune pathways differ significantly between Crohn's disease samples and non-IBD/control samples, and how well do those features separate the groups?

## Repository Structure
- `src/config.py`: File paths, dataset ID, and analysis thresholds
- `src/01_download_and_clean.py`: Loads raw expression/count tables, aligns sample metadata, filters noisy features, and writes cleaned tables to `data/processed/`
- `src/02_analyze.py`: Runs group comparisons, multiple-testing correction, and saves ranked results to `results/significant_features.csv`
- `src/03_plot_results.py`: Generates summary plots (such as PCA, volcano, and top-feature figures) in `results/`
- `src/04_model_baseline.py`: Optional cross-validated baseline classifier (`scikit-learn`)
- `results/`: Generated tables and figures

## Setup & Usage
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

python src/01_download_and_clean.py
python src/02_analyze.py
python src/03_plot_results.py

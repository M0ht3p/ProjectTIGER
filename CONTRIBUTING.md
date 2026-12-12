# Contributing to Project TIGER

This repository hosts **Project TIGER** (*Transcriptomic & Immune Gut Evaluation Reproducible*), a Python pipeline investigating transcriptomic and immune gene-expression differences between Crohn's disease and control samples using public datasets.

Contributions are welcome from anyone—whether you work primarily in bioinformatics, immunology, statistics, software engineering, or documentation. You do not need to be a senior developer or a domain specialist to contribute; clear questions, reproducibility checks, bug reports, and documentation fixes are valuable parts of scientific maintenance.

---

## Practical Inclusivity in Scientific Workflows

* **Low-barrier entry points:** Not every contributor has high-memory compute or prior familiarity with this codebase. Small improvements—such as clarifying setup steps, explaining statistical or biological terms, or flagging hard-coded assumptions—make the pipeline easier to verify and reuse.
* **Clear, jargon-aware writing:** Define domain-specific terms, thresholds, and parameters where they first appear, and document why choices were made rather than leaving implicit conventions.
* **Constructive technical review:** Keep feedback focused on code, data, methods, and reproducibility. State clearly what is blocking a change, distinguish critical issues from minor preferences, and avoid gatekeeping over style or tooling.
* **Attribution:** Credit contributors appropriately for substantive work across code, analysis, data validation, visualization, and documentation.

---

## Types of Contributions

* **Reproducibility & Environment Checks:** Test the pipeline on fresh environments or different operating systems, verify dependency compatibility (`requirements.txt`), and report missing steps or environment-specific failures.
* **Documentation & Methods Clarity:** Improve `README.md`, document inputs/outputs and script behavior in `src/`, and clarify preprocessing, normalization, differential expression, or immune-pathway steps.
* **Analysis & Visualization (`src/`):** Fix bugs, improve modularity, make figures readable (including clear labels and colorblind-safe palettes such as in `04_visualize.py`), and document seeds, versions, and assumptions.
* **Dataset & Validation Feedback:** Flag issues with public dataset handling, metadata assumptions, or edge cases while keeping `data/raw` and `.gitignore` aligned with repository rules.
* **Issues & Questions:** Open an issue when something is unclear, broken, or worth investigating. Asking how a step works often reveals gaps in documentation.

---

## Workflow

1. **Inspect the repository:** Review `README.md`, `requirements.txt`, `.gitignore`, `data/raw`, and the scripts under `src/`.
2. **Fork and clone:**
   ```bash
   git clone [https://github.com/](https://github.com/)<your-username>/ProjectTIGER.git
   cd ProjectTIGER

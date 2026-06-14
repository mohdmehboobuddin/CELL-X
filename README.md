# CELL-X: Cell-Type and Disease-State Prioritization Framework for Type 2 Diabetes

This repository contains the complete computational workflow used to prioritize Type 2 Diabetes (T2D) genes through integration of genetic evidence, single-cell transcriptomics, disease progression analysis, and validation against established T2D genes.

---

## Graphical Abstract

![CELL-X Graphical Abstract](results/figures/graphical_abstract.png)

---

## Project Overview

Genome-wide association studies (GWAS) have identified hundreds of loci associated with Type 2 Diabetes risk. However, translating these loci into biologically relevant disease genes remains challenging.

CELL-X integrates:

- Fine-mapped genetic evidence
- Gene-level posterior probabilities
- Single-cell pancreatic islet transcriptomics
- Cell-type relevance scoring
- Disease progression analysis
- Disease relevance scoring (DRS)
- Validation against known T2D genes

The goal is to bridge genetic association signals with biologically meaningful disease mechanisms.

---

## Repository Structure

```text
CELL-X/

├── data/
│   ├── raw/
│   ├── external/
│   └── processed/
│
├── docs/
│
├── notebooks/
│
├── results/
│   ├── figures/
│   ├── tables/
│   └── reports/
│
├── src/
│
├── tests/
│
└── README.md
```

---

## Dataset

### Integrated Islet Atlas

- 245,878 cells
- 26,936 genes

Major cell populations:

- Beta
- Alpha
- Delta
- Gamma
- Ductal
- Acinar
- Stellate

Disease states:

- Normal
- Prediabetes
- Type 2 Diabetes

---

## CELL-X Workflow

GWAS

↓

Fine Mapping

↓

Gene Evidence Generation

↓

Single-Cell Atlas Integration

↓

Cell Relevance Score (CRS)

↓

Disease Progression Analysis

↓

Disease Relevance Score (DRS)

↓

Validation

---

## Cell Relevance Score (CRS)

CRS combines:

- Gene-level posterior probability
- Cell-type expression
- Single-cell transcriptomic evidence

Cell types evaluated:

- Beta
- Alpha
- Delta
- Gamma

Observed ranking:

Beta > Gamma > Delta > Alpha

---

## Disease Progression Analysis

Expression changes were evaluated across:

Normal → Prediabetes → Type 2 Diabetes

Disease-associated expression shifts were quantified for prioritized genes.

---

## Disease Relevance Score (DRS)

DRS integrates:

- Genetic evidence
- Cell-specific expression
- Disease progression signal

to prioritize biologically relevant T2D genes.

Examples of highly ranked genes:

- SLC30A8
- GLIS3
- GCK
- TCF7L2
- PROX1
- DGKB

---

## Validation

Known T2D Gene Recovery

| Ranking Cutoff | Recovery |
|---------------|----------|
| Top 10 | 9 / 10 |
| Top 20 | 19 / 20 |
| Top 30 | 26 / 30 |
| Overall | 30 / 30 |

---

## Figures

Generated figures include:

- CELL-X Framework
- Integrated Islet Atlas Overview
- Cell Relevance Score Ranking
- Disease Progression Heatmap
- Disease Relevance Score Ranking
- Validation Recovery
- Gene Disease Trajectories
- Disease Shift Summary
- Graphical Abstract

---

## Software and Computational Environment

- Python 3.12
- pandas
- numpy
- matplotlib
- scanpy
- anndata

---

## Data Sources

- Integrated Islet Atlas
- Human pancreatic single-cell RNA-seq datasets
- Fine-mapped Type 2 Diabetes GWAS signals

Large raw datasets are not hosted in this repository.

---

## Future Directions

- Additional disease cohorts
- Multi-omics integration
- Drug target prioritization
- Cross-disease applications
- Automated reporting pipeline

---

## Author

Mohd Mehboobuddin

Department of Life Sciences

Osmania University, India

---

## Citation

If you use CELL-X in academic work, please cite the associated manuscript.

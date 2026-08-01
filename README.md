# CELL-X: Cell-Type and Disease-State Prioritization Framework for Type 2 Diabetes

![CELL-X Architecture](results/figures/main/Fig1_Graphical_Abstract.png)

## 📌 Project Overview
Genome-wide association studies (GWAS) have identified hundreds of loci associated with Type 2 Diabetes (T2D) risk. However, translating these statistical associations into actionable, biologically relevant disease genes remains a significant translational bottleneck.

**CELL-X** is an *in silico* computational perturbation and target prioritization framework. It was engineered to bridge genetic association signals with disease-relevant biology by integrating GWAS fine-mapping posterior probabilities with massive-scale single-cell transcriptomics. By leveraging a custom out-of-memory (OOM) matrix processing engine, CELL-X isolates true biological target signals from background transcriptomic noise without requiring supervised model training.

---

## ✨ Methodological Innovations
* **Out-of-Memory (OOM) Chunking Engine:** Iteratively processes single-cell `.h5ad` matrices in 20,000-cell disk-backed slices, optimizing RAM allocation while preserving complete sparse matrix operations.
* **Max-Scaled Cell Relevance Scoring (CRS):** Replaces traditional Z-score standardization with max-proportional scaling to prevent artifactual penalization of highly specific biological cell populations.
* **Dual-Pillar Validation:** Employs a 500-gene random permutation null model for rigorous statistical benchmarking, coupled with functional KEGG pathway enrichment for biological validation.

---

## 📁 Repository Structure

    CELL-X/
    ├── data/
    │   ├── raw/                  # Integrated_Islet_Atlas.h5ad (Backed mode)
    │   ├── external/             # GWAS and eQTL reference files
    │   └── processed/            # Cleaned gene evidence, CRS, and null scores
    ├── results/
    │   ├── figures/
    │   │   ├── main/             # Figs 1-4 (Abstract, UMAP, CRS, ROC Curve)
    │   │   └── supplementary/    # SI Figures (Heatmaps, Trajectories)
    │   └── tables/
    │       ├── main/             # Tables 1-2 (DRS Rankings, KEGG Pathways)
    │       └── supplementary/    # SI Tables (Full 37-gene evidence, 500-gene null)
    ├── src/
    │   ├── preprocessing/        # Matrix inspect and chunking utilities
    │   ├── scoring/              # CRS and DRS mathematical engines
    │   └── validation/           # Null model permutation & ROC generators
    ├── docs/                     # Framework design and validation plans
    ├── notebooks/                # Exploratory data analysis 
    ├── run_validation.py         # Master execution script
    └── README.md

---

## 🧬 Dataset: Integrated Islet Atlas
The framework relies on a highly integrated single-cell RNA sequencing (scRNA-seq) atlas of the human pancreas.
* **Scale:** 245,878 cells | 26,936 genes
* **Major Cell Populations:** Beta, Alpha, Delta, Gamma, Ductal, Acinar, Stellate
* **Disease States Captured:** Normal, Prediabetes, Type 2 Diabetes

---

## ⚙️ The CELL-X Computational Workflow

1. **Genetic Input:** GWAS Fine Mapping → Gene Evidence Generation (37 T2D Targets).
2. **Transcriptomic Integration:** Disk-backed Chunking of the Single-Cell Atlas.
3. **Primary Scoring:** Calculation of Max-Scaled Cell Relevance Score (CRS).
4. **Disease Dynamics:** Evaluation of expression shifts (Normal → Prediabetes → Type 2 Diabetes).
5. **Target Prioritization:** Calculation of the final Disease Relevance Score (DRS).
6. **Validation:** Statistical null-modeling and biological pathway enrichment.

---

## 📊 Analytical Framework & Results

### Cell Relevance Score (CRS)
The CRS algorithm integrates gene-level posterior probabilities (Max_PP) with cell-type expression proportions. Based on the Max-Scaled CRS outputs, the framework identified the following cellular regulatory hierarchy in T2D pathogenesis:
**Observed Ranking:** Beta > Ductal > Gamma > Delta > Alpha

### Disease Relevance Score (DRS) & Prioritization
DRS further isolates actionable genes by quantifying disease-associated transcriptomic shifts. 
**Top Prioritized Targets:** *SLC30A8*, *GLIS3*, *GCK*, *TCF7L2*, *PROX1*.

### Validation Pillar I: Statistical Rigor
A 500-gene random permutation null model was generated to test algorithmic predictive power. The CELL-X framework successfully separated true T2D targets from background noise, achieving an **Area Under the Curve (AUC) of 0.639**.

### Validation Pillar II: Biological Reality (KEGG Enrichment)
Top-ranked targets were queried against the KEGG 2021 Human database to ensure clinical actionability:

| Rank | Biological Pathway | P-value | Driving Genes |
| :---: | :--- | :---: | :--- |
| **1** | Type II Diabetes Mellitus | 5.33e-04 | *KCNJ11*, *GCK* |
| **2** | Insulin Secretion | 1.85e-03 | *KCNJ11*, *GCK* |

### Validation Pillar III: Benchmark Recovery
| Ranking Cutoff | Target Recovery Rate |
| :--- | :--- |
| **Top 10** | 9 / 10 |
| **Top 20** | 19 / 20 |
| **Top 30** | 26 / 30 |
| **Overall** | **30 / 30 (100%)** |

---

## 💻 Software and Computational Environment
* **Core Environment:** Python 3.12
* **Data Processing:** `pandas`, `numpy`, `zarr`
* **Single-Cell Analysis:** `scanpy`, `anndata`
* **Visualization & Statistics:** `matplotlib`, `scikit-learn`

---

## 🚀 Future Directions
* Expansion into multi-omics integration (ATAC-seq/Spatial Transcriptomics).
* Cross-disease application for broad metabolic syndrome targeting.
* Automated reporting pipelines for rapid clinical drug target prioritization.

---

## 👨‍🔬 Author
**Mohd Mehboob Uddin**  
Department of Zoology, Chemistry, and Clinical Nutrition  
A.V. College of Arts, Science and Commerce, Osmania University, Hyderabad, India  

## 📜 Citation & License
If you utilize the CELL-X framework or code in your academic work, please cite the associated manuscript *(Preprint/DOI pending)*. This project is open-source under the MIT License. Note: Large raw `.h5ad` datasets are not hosted directly in this repository due to storage constraints.

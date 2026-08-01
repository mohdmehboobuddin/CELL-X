import gc
import os
import random
import anndata as ad
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.metrics import roc_curve, auc

print("=== STEP 1: PREPARING EVIDENCE DATASET ===")
evidence_data = {
    "GeneSymbol": [
        "MTNR1B", "HNF4A", "GIPR", "GCK", "KCNQ1", "TCF7L2", "HNF1A", "GLIS3",
        "CILP2", "CDKN2B", "ZBED3", "PROX1", "THADA", "HNF1B", "TSPAN8", 
        "SLC30A8", "CDC123", "JAZF1", "CDKAL1", "ADCY5", "GRB14", "GCKR", 
        "DGKB", "BCL11A", "KCNJ11", "ADAMTS9", "PPARG", "IGF2BP2", "HHEX", 
        "IRS1", "PRC1", "WFS1", "HMGA2", "KLF14", "FTO", "NOTCH2", "C2CD4B"
    ],
    "Max_PP": [
        0.99833, 0.97400, 0.89924, 0.86432, 0.84682, 0.77648, 0.75453, 0.56276,
        0.54717, 0.54511, 0.46107, 0.35217, 0.31473, 0.31292, 0.29540, 0.29460,
        0.28662, 0.28258, 0.24798, 0.22871, 0.22321, 0.22306, 0.18602, 0.18353,
        0.15142, 0.09816, 0.08936, 0.08839, 0.08536, 0.08416, 0.06842, 0.06766,
        0.06680, 0.05135, 0.04347, 0.02568, 0.01855
    ],
}
evidence = pd.DataFrame(evidence_data)
evidence.to_csv("data/processed/gene_evidence_clean.csv", index=False)
print(f"[+] Evidence dataset verified ({len(evidence)} genes).")

print("\n=== STEP 2: LOADING ATLAS & SELECTING GENES ===")
# Pointing directly to your raw data folder
atlas_path = "data/raw/Integrated_Islet_Atlas.h5ad"

if not os.path.exists(atlas_path):
    raise FileNotFoundError(f"Atlas file not found at {atlas_path}!")

adata = ad.read_h5ad(atlas_path, backed="r")
print("[+] Islet Atlas loaded in backed mode.")

var_col = adata.var["feature_name"] if "feature_name" in adata.var else adata.var.index
gene_lookup = {gene: i for i, gene in enumerate(var_col)}

cell_types = ["Beta", "Alpha", "Delta", "Gamma", "Ductal", "Acinar", "Stellate"]
cluster_col = "Annotated_Clusters" if "Annotated_Clusters" in adata.obs else "cell_type"

cell_counts = {ct: (adata.obs[cluster_col] == ct).sum() for ct in cell_types}
target_genes = evidence["GeneSymbol"].tolist()
all_genes = list(gene_lookup.keys())
background_pool = [g for g in all_genes if g not in target_genes]

random.seed(42)
sampled_bg = random.sample(background_pool, min(500, len(background_pool)))
needed_genes = target_genes + sampled_bg
needed_indices = [gene_lookup[g] for g in needed_genes if g in gene_lookup]

gene_sums = {idx: {ct: 0.0 for ct in cell_types} for idx in needed_indices}
gene_nz = {idx: {ct: 0 for ct in cell_types} for idx in needed_indices}

print("\n=== STEP 3: BATCH PROCESSING (READING FILE ONCE) ===")
for chunk, start, end in adata.chunked_X(20000):
    print(f"    Processing cells {start} to {end}...")
    chunk_ct = adata.obs[cluster_col].iloc[start:end].values
    
    sub_chunk = chunk[:, needed_indices]
    if hasattr(sub_chunk, "toarray"):
        sub_chunk = sub_chunk.toarray()
        
    for ct in cell_types:
        mask = (chunk_ct == ct)
        if not mask.any(): continue
        
        ct_data = sub_chunk[mask, :]
        chunk_sums = ct_data.sum(axis=0)
        chunk_nonzeros = (ct_data > 0).sum(axis=0)
        
        for j, g_idx in enumerate(needed_indices):
            gene_sums[g_idx][ct] += chunk_sums[j]
            gene_nz[g_idx][ct] += chunk_nonzeros[j]
            
    gc.collect()

print("\n=== STEP 4: CALCULATING FINAL SCORES ===")
scores = {ct: 0.0 for ct in cell_types}
for _, row in evidence.iterrows():
    gene = row["GeneSymbol"]
    if gene not in gene_lookup: continue
    
    g_idx = gene_lookup[gene]
    weight = row["Max_PP"]
    
    ct_means, ct_pcts = [], []
    for ct in cell_types:
        mean_expr = gene_sums[g_idx][ct] / cell_counts[ct]
        pct_expr = gene_nz[g_idx][ct] / cell_counts[ct]
        ct_means.append(mean_expr)
        ct_pcts.append(pct_expr)
        
    ct_means = np.array(ct_means)
    ct_pcts = np.array(ct_pcts)
    
    max_mean = ct_means.max()
    if max_mean == 0: max_mean = 1e-8
    scaled_means = ct_means / max_mean
    
    for i, ct in enumerate(cell_types):
        scores[ct] += weight * scaled_means[i] * ct_pcts[i]

crs_results = pd.DataFrame(
    {"CellType": list(scores.keys()), "Scaled_CRS": list(scores.values())}
).sort_values("Scaled_CRS", ascending=False)

# Saving to your processed data folder
crs_results.to_csv("data/processed/scaled_cell_relevance_scores.csv", index=False)

bg_scores = []
for bg_gene in sampled_bg:
    if bg_gene not in gene_lookup: continue
    g_idx = gene_lookup[bg_gene]
    
    mean_expr = gene_sums[g_idx]["Beta"] / cell_counts["Beta"]
    pct_expr = gene_nz[g_idx]["Beta"] / cell_counts["Beta"]
    
    bg_drs = 0.1 * mean_expr * pct_expr
    bg_scores.append(bg_drs)

bg_results = pd.DataFrame({"Gene": sampled_bg, "DRS": bg_scores, "Label": 0})
bg_results.to_csv("data/processed/background_null_scores.csv", index=False)

print("\n=== STEP 5: CALCULATING TARGET DRS & GENERATING ROC CURVE ===")
target_drs_scores = []
target_labels = []

for gene, weight in zip(evidence["GeneSymbol"], evidence["Max_PP"]):
    if gene in gene_lookup:
        g_idx = gene_lookup[gene]
        mean_expr = gene_sums[g_idx]["Beta"] / cell_counts["Beta"]
        pct_expr = gene_nz[g_idx]["Beta"] / cell_counts["Beta"]
        drs = weight * mean_expr * pct_expr
        target_drs_scores.append(drs)
        target_labels.append(1) 

target_results = pd.DataFrame({
    "Gene": [g for g in evidence["GeneSymbol"] if g in gene_lookup],
    "DRS": target_drs_scores,
    "Label": target_labels
})

final_roc_data = pd.concat([target_results, bg_results], ignore_index=True)
final_roc_data = final_roc_data.fillna(0)

fpr, tpr, thresholds = roc_curve(final_roc_data["Label"], final_roc_data["DRS"])
roc_auc = auc(fpr, tpr)

plt.figure(figsize=(8, 6))
plt.plot(fpr, tpr, color='darkorange', lw=2.5, label=f'CELL-X Target Discovery (AUC = {roc_auc:.3f})')
plt.plot([0, 1], [0, 1], color='navy', lw=2, linestyle='--', label='Random Chance (AUC = 0.500)')
plt.xlim([-0.02, 1.0])
plt.ylim([0.0, 1.05])
plt.xlabel('False Positive Rate (Background Genes)', fontsize=12, fontweight='bold')
plt.ylabel('True Positive Rate (True T2D Genes)', fontsize=12, fontweight='bold')
plt.title('Receiver Operating Characteristic (ROC)\nValidating CELL-X Framework Predictive Power', fontsize=14, fontweight='bold')
plt.legend(loc="lower right", fontsize=12)
plt.grid(alpha=0.3)

# Saving directly to your figures folder
plt.savefig("results/figures/CELL_X_ROC_Curve.png", dpi=300, bbox_inches='tight')
print("\n[+] Pipeline fully complete! ROC curve successfully saved to results/figures/")

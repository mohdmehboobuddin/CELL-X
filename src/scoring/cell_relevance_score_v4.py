import pandas as pd
import anndata as ad
import numpy as np

print("Loading evidence...")
evidence = pd.read_csv(
    "/home/mehboob/CELL-X/data/processed/gene_evidence_clean.csv"
)

print("Opening atlas...")
adata = ad.read_h5ad(
    "/home/mehboob/CELL-X/data/raw/scrna/Integrated_Islet_Atlas.h5ad",
    backed="r"
)

# ------------------------
# Build gene lookup
# ------------------------
gene_lookup = {
    gene: i
    for i, gene in enumerate(
        adata.var["feature_name"]
    )
}

# ------------------------
# Cell types
# ------------------------
cell_types = [
    "Beta",
    "Alpha",
    "Delta",
    "Gamma",
    "Ductal",
    "Acinar",
    "Stellate"
]

# ------------------------
# Precompute indices
# ------------------------
cell_indices = {}
for ct in cell_types:
    mask = (
        adata.obs["Annotated_Clusters"]
        == ct
    )
    idx = np.where(mask)[0]
    cell_indices[ct] = idx
    print(f"{ct}: {len(idx)} cells")

# ------------------------
# Initialize scores
# ------------------------
scores = {
    ct: 0.0
    for ct in cell_types
}
matched_genes = 0

# ------------------------
# Main Scaled CRS loop
# ------------------------
for _, row in evidence.iterrows():
    gene = row["GeneSymbol"]
    weight = row["Max_PP"]

    if gene not in gene_lookup:
        continue

    matched_genes += 1
    gene_idx = gene_lookup[gene]

    print(f"Processing {gene} (weight={weight:.4f})")

    # Temporary lists to hold metrics for scaling
    ct_means = []
    ct_pcts = []

    for ct in cell_types:
        idx = cell_indices[ct]
        expr = adata.X[idx, gene_idx]
        
        # Handle sparse matrices correctly
        if hasattr(expr, "toarray"):
            expr = expr.toarray().flatten()
        else:
            expr = np.asarray(expr).flatten()

        mean_expr = float(expr.mean())
        pct_expr = float((expr > 0).mean())  # Fraction of cells expressing > 0
        
        ct_means.append(mean_expr)
        ct_pcts.append(pct_expr)
        
    # Convert to numpy arrays for vector math
    ct_means = np.array(ct_means)
    ct_pcts = np.array(ct_pcts)
    
    # Calculate Z-score of the means across the 7 cell types
    mu = ct_means.mean()
    sigma = ct_means.std()
    
    if sigma == 0:
        sigma = 1e-8  # Prevent division by zero
        
    z_scores = (ct_means - mu) / sigma

    # Add the newly scaled and weighted score to cumulative totals
    for i, ct in enumerate(cell_types):
        scores[ct] += (weight * z_scores[i] * ct_pcts[i])

# ------------------------
# Save results
# ------------------------
results = pd.DataFrame({
    "CellType": list(scores.keys()),
    "Scaled_CRS": list(scores.values())
})

results = results.sort_values(
    "Scaled_CRS",
    ascending=False
)

print("\n====================")
print("CELL-X SCALED CRS RESULTS")
print("====================\n")
print(results)

output_file = (
    "/home/mehboob/CELL-X/data/processed/"
    "scaled_cell_relevance_scores.csv"
)

results.to_csv(
    output_file,
    index=False
)

print(f"\nSaved: {output_file}")
print(f"Matched genes: {matched_genes}")

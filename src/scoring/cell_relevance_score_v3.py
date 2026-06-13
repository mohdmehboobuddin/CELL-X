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

    print(
        f"{ct}: {len(idx)} cells"
    )

# ------------------------
# Initialize scores
# ------------------------

scores = {
    ct: 0.0
    for ct in cell_types
}

matched_genes = 0

# ------------------------
# Main CRS loop
# ------------------------

for _, row in evidence.iterrows():

    gene = row["GeneSymbol"]
    weight = row["Max_PP"]

    if gene not in gene_lookup:
        continue

    matched_genes += 1

    gene_idx = gene_lookup[gene]

    print(
        f"Processing {gene} "
        f"(weight={weight:.4f})"
    )

    for ct in cell_types:

        idx = cell_indices[ct]

        expr = adata.X[idx, gene_idx]

        mean_expr = float(expr.mean())

        scores[ct] += (
            weight * mean_expr
        )

# ------------------------
# Save results
# ------------------------

results = pd.DataFrame({
    "CellType": list(scores.keys()),
    "CRS": list(scores.values())
})

results = results.sort_values(
    "CRS",
    ascending=False
)

print("\n====================")
print("CELL-X CRS RESULTS")
print("====================\n")

print(results)

output_file = (
    "/home/mehboob/CELL-X/data/processed/"
    "cell_relevance_scores.csv"
)

results.to_csv(
    output_file,
    index=False
)

print(
    f"\nSaved: {output_file}"
)

print(
    f"Matched genes: {matched_genes}"
)

import pandas as pd
import anndata as ad
import numpy as np

# ----------------------------
# Load gene evidence
# ----------------------------

evidence = pd.read_csv(
    "/home/mehboob/CELL-X/data/processed/gene_evidence_clean.csv"
)

# ----------------------------
# Load atlas (read-only)
# ----------------------------

adata = ad.read_h5ad(
    "/home/mehboob/CELL-X/data/raw/scrna/Integrated_Islet_Atlas.h5ad",
    backed="r"
)

# ----------------------------
# Build gene lookup
# ----------------------------

gene_to_idx = {
    gene: idx
    for idx, gene in enumerate(
        adata.var["feature_name"]
    )
}

# ----------------------------
# Cell types of interest
# ----------------------------

cell_types = [
    "Beta",
    "Alpha",
    "Delta",
    "Gamma",
    "Ductal",
    "Acinar",
    "Stellate"
]

results = []

for cell_type in cell_types:

    mask = (
        adata.obs["Annotated_Clusters"]
        == cell_type
    )

    cell_indices = np.where(mask)[0]

    score = 0.0
    matched_genes = 0

    for _, row in evidence.iterrows():

        gene = row["GeneSymbol"]
        weight = row["Max_PP"]

        if gene not in gene_to_idx:
            continue

        gene_idx = gene_to_idx[gene]

        expr = adata.X[
            cell_indices,
            gene_idx
        ]

        mean_expr = float(expr.mean())

        score += weight * mean_expr
        matched_genes += 1

    results.append({
        "CellType": cell_type,
        "CRS": round(score, 4),
        "MatchedGenes": matched_genes
    })

# ----------------------------
# Save results
# ----------------------------

crs = pd.DataFrame(results)

crs = crs.sort_values(
    "CRS",
    ascending=False
)

print("\nCELL-X Cell Relevance Scores\n")
print(crs)

crs.to_csv(
    "/home/mehboob/CELL-X/data/processed/cell_relevance_scores.csv",
    index=False
)

print(
    "\nSaved: data/processed/cell_relevance_scores.csv"
)

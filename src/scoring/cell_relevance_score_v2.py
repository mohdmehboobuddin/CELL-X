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

# Gene lookup
gene_lookup = {
    gene: idx
    for idx, gene in enumerate(
        adata.var["feature_name"]
    )
}

cell_types = [
    "Beta",
    "Alpha",
    "Delta",
    "Gamma",
    "Ductal",
    "Acinar",
    "Stellate"
]

scores = {
    ct: 0.0
    for ct in cell_types
}

matched = 0

for _, row in evidence.iterrows():

    gene = row["GeneSymbol"]
    weight = row["Max_PP"]

    if gene not in gene_lookup:
        continue

    gene_idx = gene_lookup[gene]

    print(f"Processing {gene}")

    matched += 1

    for ct in cell_types:

        mask = (
            adata.obs["Annotated_Clusters"]
            == ct
        )

        idx = np.where(mask)[0]

        # One gene only
        vec = adata.X[idx, gene_idx]

        mean_expr = float(vec.mean())

        scores[ct] += (
            weight * mean_expr
        )

results = pd.DataFrame({
    "CellType": scores.keys(),
    "CRS": scores.values()
})

results = results.sort_values(
    "CRS",
    ascending=False
)

print("\nCELL-X CRS\n")
print(results)

results.to_csv(
    "/home/mehboob/CELL-X/data/processed/cell_relevance_scores.csv",
    index=False
)

print("\nSaved CRS table.")
print(f"Matched genes: {matched}")

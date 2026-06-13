import pandas as pd
import anndata as ad
import numpy as np

print("Loading gene evidence...")

evidence = pd.read_csv(
    "/home/mehboob/CELL-X/data/processed/gene_evidence_clean.csv"
)

target_genes = set(evidence["GeneSymbol"])

print(f"Target genes: {len(target_genes)}")

print("Opening atlas...")

adata = ad.read_h5ad(
    "/home/mehboob/CELL-X/data/raw/scrna/Integrated_Islet_Atlas.h5ad",
    backed="r"
)

feature_names = adata.var["feature_name"]

keep_idx = [
    i
    for i, gene in enumerate(feature_names)
    if gene in target_genes
]

matched_genes = feature_names.iloc[keep_idx].tolist()

print(f"Matched genes: {len(matched_genes)}")

print("Creating reduced matrix...")

adata_small = adata[:, keep_idx].to_memory()

output_file = (
    "/home/mehboob/CELL-X/data/processed/"
    "t2d_gene_matrix.h5ad"
)

adata_small.write(output_file)

print("\nSaved:")
print(output_file)

print("\nGenes retained:")
print(matched_genes)

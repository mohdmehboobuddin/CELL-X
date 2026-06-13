import anndata as ad

genes_to_check = [
    "MTNR1B",
    "TCF7L2",
    "GCK",
    "KCNJ11",
    "PPARG",
    "HNF4A",
    "SLC30A8"
]

adata = ad.read_h5ad(
    "/home/mehboob/CELL-X/data/raw/scrna/Integrated_Islet_Atlas.h5ad",
    backed="r"
)

features = set(adata.var["feature_name"])

print("\nGene Presence Check\n")

for gene in genes_to_check:
    print(f"{gene}: {gene in features}")

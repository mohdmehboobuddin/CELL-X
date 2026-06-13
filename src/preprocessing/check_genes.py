import anndata as ad

adata = ad.read_h5ad(
    "/home/mehboob/CELL-X/data/raw/scrna/TabulaSapiens_Pancreas.h5ad",
    backed="r"
)

genes = [
    "TCF7L2",
    "KCNJ11",
    "GCK",
    "PPARG",
    "HNF4A",
    "MTNR1B"
]

feature_names = set(adata.var["feature_name"])

print("\nGene Check:\n")

for gene in genes:
    print(gene, "->", gene in feature_names)

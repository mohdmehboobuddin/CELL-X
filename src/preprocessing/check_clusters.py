import anndata as ad

adata = ad.read_h5ad(
    "/home/mehboob/CELL-X/data/raw/scrna/Integrated_Islet_Atlas.h5ad",
    backed="r"
)

counts = (
    adata.obs["Annotated_Clusters"]
    .value_counts()
)

print(counts)

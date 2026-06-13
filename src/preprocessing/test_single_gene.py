import anndata as ad

adata = ad.read_h5ad(
    "/home/mehboob/CELL-X/data/raw/scrna/Integrated_Islet_Atlas.h5ad",
    backed="r"
)

print("\nFirst 10 var rows:\n")

print(
    adata.var[
        ["feature_name"]
    ].head(10)
)

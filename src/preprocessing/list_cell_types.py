import anndata as ad

adata = ad.read_h5ad(
    "/home/mehboob/CELL-X/data/raw/scrna/TabulaSapiens_Pancreas.h5ad",
    backed="r"
)

cell_types = adata.obs["cell_type"].value_counts()

print(cell_types)

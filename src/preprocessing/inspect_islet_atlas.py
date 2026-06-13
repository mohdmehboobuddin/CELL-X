import anndata as ad

path = "/home/mehboob/CELL-X/data/raw/scrna/Integrated_Islet_Atlas.h5ad"

print("Opening atlas...")

adata = ad.read_h5ad(path, backed="r")

print("Shape:", adata.shape)
print("\nOBS columns:")
print(list(adata.obs.columns)[:20])

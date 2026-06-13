import anndata as ad

file_path = "/home/mehboob/CELL-X/data/raw/scrna/TabulaSapiens_Pancreas.h5ad"

print("Opening file...")

adata = ad.read_h5ad(file_path, backed="r")

print("\nShape:")
print(adata.shape)

print("\nOBS columns:")
print(list(adata.obs.columns))

print("\nVAR columns:")
print(list(adata.var.columns))

print("\nFirst 20 genes:")
print(adata.var_names[:20].tolist())

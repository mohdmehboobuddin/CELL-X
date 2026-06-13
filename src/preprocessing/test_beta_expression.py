import anndata as ad
import numpy as np

print("Opening atlas...")

adata = ad.read_h5ad(
    "/home/mehboob/CELL-X/data/raw/scrna/Integrated_Islet_Atlas.h5ad",
    backed="r"
)

gene_lookup = {
    gene: i
    for i, gene in enumerate(
        adata.var["feature_name"]
    )
}

gene_idx = gene_lookup["MTNR1B"]

print("Gene index:", gene_idx)

mask = (
    adata.obs["Annotated_Clusters"]
    == "Beta"
)

beta_idx = np.where(mask)[0]

print("Beta cells:", len(beta_idx))

x = adata.X[beta_idx, gene_idx]

print(type(x))
print(x.shape)

print("Mean expression:")
print(x.mean())

import anndata as ad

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

# Test with 50,000 cells
x = adata.X[0:50000, gene_idx]

print(type(x))
print(x.shape)
print(x.mean())

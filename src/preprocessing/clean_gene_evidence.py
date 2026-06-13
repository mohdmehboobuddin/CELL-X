import pandas as pd

input_file = "/home/mehboob/CELL-X/data/processed/gene_evidence.csv"
output_file = "/home/mehboob/CELL-X/data/processed/gene_evidence_clean.csv"

df = pd.read_csv(input_file)

# Extract gene symbol before first dot
df["GeneSymbol"] = df["Gene"].str.split(".").str[0]

# Keep highest evidence per gene
df = (
    df.sort_values("Max_PP", ascending=False)
      .drop_duplicates(subset=["GeneSymbol"])
)

df.to_csv(output_file, index=False)

print(df[["Gene", "GeneSymbol", "Max_PP"]].head(20))

print(f"\nSaved: {output_file}")

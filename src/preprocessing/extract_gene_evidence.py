import os
import pandas as pd

DATA_DIR = os.path.expanduser(
    "~/CELL-X/data/raw/gwas/DIAGRAM_Gaulton_2015_CredibleSets"
)

results = []

for filename in os.listdir(DATA_DIR):

    if not filename.endswith(".out"):
        continue

    gene = filename.replace("credset.", "").replace(".out", "")

    filepath = os.path.join(DATA_DIR, filename)

    try:
        df = pd.read_csv(
            filepath,
            sep=r"\s+",
            header=None,
            engine="python"
        )

        if len(df.columns) < 6:
            continue

        df.columns = [
            "SNP",
            "CHR",
            "POS",
            "STAT",
            "POSTERIOR_PROB",
            "PVALUE"
        ]

        top_row = df.loc[df["POSTERIOR_PROB"].idxmax()]

        results.append({
            "Gene": gene,
            "Top_SNP": top_row["SNP"],
            "Max_PP": top_row["POSTERIOR_PROB"],
            "PValue": top_row["PVALUE"]
        })

    except Exception as e:
        print(f"Error processing {filename}: {e}")

results_df = pd.DataFrame(results)

results_df = results_df.sort_values(
    by="Max_PP",
    ascending=False
)

output_path = os.path.expanduser(
    "~/CELL-X/data/processed/gene_evidence.csv"
)

results_df.to_csv(output_path, index=False)

print(results_df.head(10))
print(f"\nSaved to: {output_path}")

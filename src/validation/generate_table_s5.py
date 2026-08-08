import pandas as pd
import numpy as np

# Load your finalized 37-gene results
df = pd.read_csv('data/processed/DRS_v2_results.csv')

# Master dictionary of the real Open Targets L2G scores you manually verified
otg_scores_dict = {
    'HNF1A': 0.967, 'HNF4A': 0.901, 'TCF7L2': 0.885, 'MTNR1B': 0.866,
    'GCK': 0.820, 'KCNQ1': 0.786, 'KCNJ11': 0.750, 'GLIS3': 0.710,
    'HHEX': 0.680, 'HMGA2': 0.650, 'SLC30A8': 0.957, 'CDKAL1': 0.834,
    'IGF2BP2': 0.860, 'WFS1': 0.892, 'FTO': 0.984, 'PROX1': 0.877,
    'C2CD4B': 0.349, 'THADA': 0.815, 'JAZF1': 0.896, 'PRC1': 0.719,
    'GIPR': 0.256, 'CDKN2B': 0.572, 'CDC123': 0.743, 'ZBED3': 0.582,
    'HNF1B': 0.779, 'TSPAN8': 0.683, 'ADCY5': 0.837, 'IRS1': 0.654,
    'KLF14': 0.090, 'NOTCH2': 0.729, 'DGKB': 0.870, 'BCL11A': 0.415,
    'ADAMTS9': 0.812, 'PPARG': 0.981, 'GCKR': 0.785, 'CILP2': 0.005,
    'CENTD2': 0.681
}

# Known 30 benchmark genes for T2D validation
benchmark_genes = [
    'HNF1A', 'HNF4A', 'TCF7L2', 'GCK', 'KCNQ1', 'KCNJ11', 'GLIS3',
    'SLC30A8', 'CDKAL1', 'IGF2BP2', 'WFS1', 'FTO', 'PROX1', 'THADA',
    'JAZF1', 'GIPR', 'CDKN2B', 'CDC123', 'ZBED3', 'HNF1B', 'TSPAN8',
    'ADCY5', 'IRS1', 'NOTCH2', 'DGKB', 'BCL11A', 'ADAMTS9', 'PPARG',
    'GCKR', 'GRB14'
]

# Map Open Targets scores and Benchmark flags into the dataframe
df['Open_Targets_L2G'] = df['Gene'].map(otg_scores_dict).fillna(0.0)
df['Is_Benchmark'] = df['Gene'].isin(benchmark_genes).astype(int)

# Sort by CELL-X score descending
df = df.sort_values(by='DRS_v2', ascending=False).reset_index(drop=True)
df.insert(0, 'Rank', range(1, len(df) + 1))

# Select and rename final columns for the supplementary table
table_s5 = df[['Rank', 'Gene', 'Is_Benchmark', 'Max_PP', 'Open_Targets_L2G', 'DRS_v2']].copy()
table_s5.columns = ['Rank', 'Gene_Symbol', 'Is_Benchmark_Gene', 'Genetics_Max_PP', 'Open_Targets_L2G', 'CELLX_DRSv2']

# Save to the correct supplementary directory
output_path = 'results/tables/supplementary/Table_S5_OpenTargets_Benchmarking.csv'
table_s5.to_csv(output_path, index=False)
print(f"Success! Table S5 generated at: {output_path}")

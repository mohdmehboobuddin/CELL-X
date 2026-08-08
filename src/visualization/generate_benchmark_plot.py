import matplotlib.pyplot as plt
import numpy as np

# ---------------------------------------------------------
# DATA INPUT SECTION
# Update the lists below with your final calculated numbers
# ---------------------------------------------------------

# The ranking thresholds
thresholds = ['Top 10', 'Top 20', 'Top 30']

# 1. Your CELL-X (DRSv2) Recovery Data (Already filled in)
cellx_recovery = [9, 19, 26]      

# 2. Genetics Only (Max_PP) Recovery Data
# TODO: Rank your 37 genes using ONLY the Max_PP column and count the benchmark genes
maxpp_recovery = [5, 12, 20] # <-- PLACEHOLDER NUMBERS: Update these 

# 3. Open Targets (L2G) Recovery Data
# TODO: Search your 37 genes on genetics.opentargets.org, rank by L2G score, and count the benchmark genes
otg_recovery = [7, 16, 24]   # <-- PLACEHOLDER NUMBERS: Update these 


# ---------------------------------------------------------
# PLOTTING SECTION
# ---------------------------------------------------------

# Set up the bar locations and width
x = np.arange(len(thresholds))  
width = 0.25  

# Create the figure with high resolution for publication
fig, ax = plt.subplots(figsize=(10, 6), dpi=300)

# Plot the three sets of bars with distinct, colorblind-friendly colors
rects1 = ax.bar(x - width, maxpp_recovery, width, label='Genetics Only (Max_PP)', color='#a6cee3', edgecolor='black')
rects2 = ax.bar(x, otg_recovery, width, label='Open Targets (L2G)', color='#1f78b4', edgecolor='black')
rects3 = ax.bar(x + width, cellx_recovery, width, label='CELL-X (DRSv2)', color='#33a02c', edgecolor='black')

# Format the axes and labels
ax.set_ylabel('Recovered Benchmark Genes', fontsize=14, fontweight='bold')
ax.set_xlabel('Prioritization Rank Cutoff', fontsize=14, fontweight='bold')
ax.set_title('Comparative Benchmark Gene Recovery', fontsize=16, fontweight='bold', pad=15)
ax.set_xticks(x)
ax.set_xticklabels(thresholds, fontsize=12)
ax.set_ylim(0, 32) # Set Y-axis slightly above 30 (the max benchmark size)

# Add a professional legend
ax.legend(fontsize=12, loc='upper left', framealpha=0.9)

# Function to attach a text label above each bar displaying its height
def autolabel(rects):
    for rect in rects:
        height = rect.get_height()
        ax.annotate(f'{height}',
                    xy=(rect.get_x() + rect.get_width() / 2, height),
                    xytext=(0, 3),  # 3 points vertical offset
                    textcoords="offset points",
                    ha='center', va='bottom', fontsize=11, fontweight='bold')

autolabel(rects1)
autolabel(rects2)
autolabel(rects3)

# Adjust layout to prevent clipping
fig.tight_layout()

# Save the figure to your main figures folder
output_path = 'results/figures/main/Fig5_Comparative_Benchmark.png'
plt.savefig(output_path, dpi=600, bbox_inches='tight')
print(f"Success! Comparative benchmark figure saved to: {output_path}")

# Optional: display the plot if running in an interactive environment
# plt.show()

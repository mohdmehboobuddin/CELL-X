import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle

# ==========================================
# CELL-X Final Graphical Abstract (Crisp & Spaced)
# ==========================================

fig, ax = plt.subplots(figsize=(16, 9))

ax.set_xlim(0, 100)
ax.set_ylim(0, 100)
ax.axis("off")

# Colors
INPUT = "#D6EAF8"
ENGINE = "#D5DBDB"
VALIDATION = "#FCF3CF"
OUTPUT = "#D5F5E3"
GREEN = "#2ECC71"
RED = "#E74C3C"
YELLOW = "#F1C40F"
BLUE = "#3498DB"

# ==========================================
# Title
# ==========================================
ax.text(50, 93, "CELL-X", fontsize=28, fontweight="bold", ha="center")
ax.text(50, 87, "Cell-Type and Disease-State Prioritization Framework for Type 2 Diabetes", fontsize=15, ha="center")

# ==========================================
# PANEL 1: INPUTS
# ==========================================
inputs = FancyBboxPatch((2, 15), 21, 62, boxstyle="round,pad=0.8", facecolor=INPUT, edgecolor="#7F8C8D", linewidth=1.5)
ax.add_patch(inputs)
ax.text(12.5, 71, "1. DATA INPUTS", fontsize=14, fontweight="bold", ha="center")

ax.text(12.5, 61, "T2D GWAS", fontsize=14, fontweight="bold", ha="center")
ax.text(12.5, 56, "37 Candidate Genes", fontsize=12, ha="center")
ax.text(12.5, 52, "(Fine-Mapped)", fontsize=10, style='italic', ha="center")

ax.text(12.5, 41, "Integrated Islet Atlas", fontsize=14, fontweight="bold", ha="center")
ax.text(12.5, 36, "245,878 Cells", fontsize=13, fontweight="bold", ha="center")
ax.text(12.5, 31, "26,936 Genes", fontsize=12, ha="center")

# Cell circles
for x, color, label in [(6.5, GREEN, "β"), (10.5, RED, "α"), (14.5, YELLOW, "δ"), (18.5, BLUE, "γ")]:
    ax.add_patch(Circle((x, 21), 1.8, color=color))
    ax.text(x, 21, label, ha="center", va="center", fontsize=12, fontweight="bold", color="white")

# ==========================================
# PANEL 2: COMPUTATION
# ==========================================
engine = FancyBboxPatch((27, 15), 21, 62, boxstyle="round,pad=0.8", facecolor=ENGINE, edgecolor="#7F8C8D", linewidth=1.5)
ax.add_patch(engine)
ax.text(37.5, 71, "2. COMPUTATION", fontsize=14, fontweight="bold", ha="center")

ax.text(37.5, 61, "OOM Chunking", fontsize=13, fontweight="bold", ha="center")
ax.text(37.5, 56, "Disk-backed matrix processing", fontsize=11, ha="center")

ax.text(37.5, 46, "Max-Scaled CRS", fontsize=13, fontweight="bold", ha="center")
ax.text(37.5, 42, "Cell Relevance Score", fontsize=11, ha="center")
ax.text(37.5, 38, "↓", fontsize=16, ha="center")

ax.text(37.5, 32, "ND → PD → T2D", fontsize=13, fontweight="bold", ha="center")
ax.text(37.5, 28, "Disease progression shifts", fontsize=11, ha="center")
ax.text(37.5, 24, "↓", fontsize=16, ha="center")

ax.text(37.5, 19, "Final DRS", fontsize=13, fontweight="bold", ha="center")

# ==========================================
# PANEL 3: VALIDATION
# ==========================================
validation = FancyBboxPatch((52, 15), 21, 62, boxstyle="round,pad=0.8", facecolor=VALIDATION, edgecolor="#7F8C8D", linewidth=1.5)
ax.add_patch(validation)
ax.text(62.5, 71, "3. VALIDATION", fontsize=14, fontweight="bold", ha="center")

ax.text(62.5, 61, "Null Model", fontsize=13, fontweight="bold", ha="center")
ax.text(62.5, 56, "500-Gene Random Permutation", fontsize=11, ha="center")

ax.text(62.5, 45, "Statistical Rigor", fontsize=13, fontweight="bold", ha="center")
ax.text(62.5, 40, "ROC Curve Analysis", fontsize=11, ha="center")
ax.text(62.5, 35, "AUC = 0.639", fontsize=14, fontweight="bold", color="#C0392B", ha="center")

ax.text(62.5, 24, "Biological Reality", fontsize=13, fontweight="bold", ha="center")
ax.text(62.5, 19, "KEGG Pathway Enrichment", fontsize=11, ha="center")

# ==========================================
# PANEL 4: DISCOVERY
# ==========================================
output = FancyBboxPatch((77, 15), 21, 62, boxstyle="round,pad=0.8", facecolor=OUTPUT, edgecolor="#7F8C8D", linewidth=1.5)
ax.add_patch(output)
ax.text(87.5, 71, "4. DISCOVERY", fontsize=14, fontweight="bold", ha="center")

ax.text(87.5, 61, "Top Cell Types", fontsize=13, fontweight="bold", ha="center")
ax.text(87.5, 56, "Beta & Ductal Cells", fontsize=11, ha="center")

# Spaced out the target list so it never overlaps
ax.text(87.5, 45, "Priority Targets", fontsize=13, fontweight="bold", ha="center")
ax.text(87.5, 39, "SLC30A8, GCK\nGLIS3, TCF7L2", fontsize=12, ha="center")

ax.text(87.5, 28, "Key Pathways", fontsize=13, fontweight="bold", ha="center")
ax.text(87.5, 23, "Type II Diabetes\nInsulin Secretion", fontsize=11, ha="center", style='italic')

# Checkmark badge
ax.add_patch(Circle((87.5, 15), 2.5, color="#27AE60", zorder=3))
ax.text(87.5, 14.8, "✓", color="white", ha="center", va="center", fontsize=18, fontweight="bold", zorder=4)

# ==========================================
# Clean, Sharp Arrows
# ==========================================
ax.annotate("", xy=(26.5, 46), xytext=(23.5, 46), arrowprops=dict(facecolor='black', width=1.5, headwidth=8, headlength=8))
ax.annotate("", xy=(51.5, 46), xytext=(48.5, 46), arrowprops=dict(facecolor='black', width=1.5, headwidth=8, headlength=8))
ax.annotate("", xy=(76.5, 46), xytext=(73.5, 46), arrowprops=dict(facecolor='black', width=1.5, headwidth=8, headlength=8))

# ==========================================
# Footer
# ==========================================
ax.text(50, 5, "Bridging Genetic Association Signals to Disease-Relevant Biology in Type 2 Diabetes", 
        fontsize=14, fontweight="bold", ha="center", color="#34495E")

plt.tight_layout()

# Save the outputs
plt.savefig("results/figures/CELLX_Graphical_Abstract_Final.png", dpi=600, bbox_inches="tight", facecolor='white')
plt.savefig("results/figures/CELLX_Graphical_Abstract_Final.jpg", dpi=600, bbox_inches="tight", facecolor='white')

print("[+] Updated Crisp & Spaced Graphical Abstract saved at 600 DPI")

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle

# ==========================================
# CELL-X Final Graphical Abstract
# ==========================================

fig, ax = plt.subplots(figsize=(16, 9))

ax.set_xlim(0, 100)
ax.set_ylim(0, 100)
ax.axis("off")

# Colors
INPUT = "#D6EAF8"
ENGINE = "#D5DBDB"
OUTPUT = "#D5F5E3"
GREEN = "#2ECC71"
RED = "#E74C3C"
YELLOW = "#F1C40F"
BLUE = "#3498DB"

# ==========================================
# Title
# ==========================================

ax.text(
    50,
    95,
    "CELL-X",
    fontsize=26,
    fontweight="bold",
    ha="center"
)

ax.text(
    50,
    90,
    "Cell-Type and Disease-State Prioritization Framework for Type 2 Diabetes",
    fontsize=13,
    ha="center"
)

# ==========================================
# INPUTS
# ==========================================

inputs = FancyBboxPatch(
    (3, 25),
    25,
    50,
    boxstyle="round,pad=0.8",
    facecolor=INPUT
)

ax.add_patch(inputs)

ax.text(
    15.5,
    70,
    "INPUTS",
    fontsize=16,
    fontweight="bold",
    ha="center"
)

ax.text(
    8,
    60,
    "🧬",
    fontsize=28
)

ax.text(
    15,
    60,
    "T2D GWAS",
    fontsize=13,
    fontweight="bold"
)

ax.text(
    15,
    54,
    "37 Genes",
    fontsize=22,
    fontweight="bold"
)

ax.text(
    8,
    43,
    "🔬",
    fontsize=28
)

ax.text(
    15,
    43,
    "Integrated Islet Atlas",
    fontsize=13,
    fontweight="bold"
)

ax.text(
    15,
    36,
    "245,878 Cells",
    fontsize=16,
    fontweight="bold"
)

ax.text(
    15,
    31,
    "26,936 Genes",
    fontsize=16,
    fontweight="bold"
)

# Cell circles

for x, color, label in [
    (8, GREEN, "β"),
    (13, RED, "α"),
    (18, YELLOW, "δ"),
    (23, BLUE, "γ"),
]:
    ax.add_patch(
        Circle(
            (x, 20),
            1.5,
            color=color
        )
    )

    ax.text(
        x,
        16,
        label,
        ha="center",
        fontsize=14,
        fontweight="bold"
    )

# ==========================================
# ENGINE
# ==========================================

engine = FancyBboxPatch(
    (37, 20),
    26,
    60,
    boxstyle="round,pad=0.8",
    facecolor=ENGINE
)

ax.add_patch(engine)

ax.text(
    50,
    73,
    "CELL-X ENGINE",
    fontsize=16,
    fontweight="bold",
    ha="center"
)

ax.text(
    50,
    60,
    "Cell Relevance Score (CRS)",
    fontsize=13,
    ha="center"
)

ax.text(
    50,
    52,
    "↓",
    fontsize=22,
    ha="center"
)

ax.text(
    50,
    44,
    "ND → PD → T2D",
    fontsize=15,
    fontweight="bold",
    ha="center"
)

ax.text(
    50,
    36,
    "↓",
    fontsize=22,
    ha="center"
)

ax.text(
    50,
    28,
    "Disease Relevance Score (DRS)",
    fontsize=13,
    ha="center"
)

# ==========================================
# OUTPUT
# ==========================================

output = FancyBboxPatch(
    (72, 25),
    25,
    50,
    boxstyle="round,pad=0.8",
    facecolor=OUTPUT
)

ax.add_patch(output)

ax.text(
    84.5,
    70,
    "DISCOVERY",
    fontsize=16,
    fontweight="bold",
    ha="center"
)

ax.text(
    84.5,
    60,
    "🏆 Beta Cells",
    fontsize=18,
    fontweight="bold",
    ha="center"
)

ax.text(
    84.5,
    55,
    "Most Relevant",
    fontsize=13,
    ha="center"
)

ax.text(
    84.5,
    43,
    "SLC30A8\nGLIS3\nGCK\nTCF7L2\nPROX1",
    fontsize=13,
    ha="center"
)

# Validation badge

badge = Circle(
    (84.5, 20),
    4.5,
    color="#27AE60"
)

ax.add_patch(badge)

ax.text(
    84.5,
    20,
    "30/30",
    color="white",
    ha="center",
    va="center",
    fontsize=13,
    fontweight="bold"
)

ax.text(
    84.5,
    12,
    "Recovered",
    ha="center",
    fontsize=11
)

# ==========================================
# Arrows
# ==========================================

ax.arrow(
    29,
    50,
    6,
    0,
    head_width=2,
    length_includes_head=True
)

ax.arrow(
    64,
    50,
    6,
    0,
    head_width=2,
    length_includes_head=True
)

# ==========================================
# Footer
# ==========================================

ax.text(
    50,
    5,
    "Bridging Genetic Association Signals to Disease-Relevant Biology in Type 2 Diabetes",
    fontsize=13,
    fontweight="bold",
    ha="center"
)

plt.tight_layout()

plt.savefig(
    "results/figures/CELLX_Graphical_Abstract_Final.png",
    dpi=600,
    bbox_inches="tight"
)

plt.savefig(
    "results/figures/CELLX_Graphical_Abstract_Final.jpg",
    dpi=600,
    bbox_inches="tight"
)

print("Saved PNG and JPG at 600 DPI")

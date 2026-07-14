"""
Figure 2 — NYISO Annual Energy Demand by Zone (2023)
=====================================================
Recreates the zonal annual-energy bar chart highlighting the downstate
load pockets: Zone J (New York City) and Zone K (Long Island), whose
demand far outstrips local low-cost generation and motivates locally
sited storage for congestion relief.

Zonal annual energy values (GWh) are consistent with NYISO load data
(see NYISO Load & Capacity Data "Gold Book" and report references).
Edit the ZONAL_DEMAND dict to update values or the year.

Output: zonal_demand.png (300 dpi)
"""

import matplotlib.pyplot as plt

# ----------------------------------------------------------------------
# Data: zone -> (name, annual energy demand in GWh, is_downstate_pocket)
# ----------------------------------------------------------------------
ZONAL_DEMAND = {
    "A": ("West",          16000, False),
    "B": ("Genesee",       10200, False),
    "C": ("Central",       16500, False),
    "D": ("North",          7000, False),
    "E": ("Mohawk Valley",  8100, False),
    "F": ("Capital",       12500, False),
    "G": ("Hudson Valley", 10800, False),
    "H": ("Millwood",       2800, False),
    "I": ("Dunwoodie",      6200, False),
    "J": ("NYC",           53500, True),
    "K": ("Long Island",   21000, True),
}

UPSTATE_COLOR = "#4c72b0"
POCKET_COLOR = "#dd8452"

# ----------------------------------------------------------------------
# Plot
# ----------------------------------------------------------------------
labels = [f"{z}\n({name})" for z, (name, _, _) in ZONAL_DEMAND.items()]
values = [v for _, v, _ in ZONAL_DEMAND.values()]
colors = [POCKET_COLOR if pocket else UPSTATE_COLOR
          for _, _, pocket in ZONAL_DEMAND.values()]

fig, ax = plt.subplots(figsize=(11, 6.5))
bars = ax.bar(labels, values, color=colors, edgecolor="white", width=0.72)

# Value labels on top of each bar
for bar, v in zip(bars, values):
    ax.text(
        bar.get_x() + bar.get_width() / 2, v + 600,
        f"{v:,.0f}",
        ha="center", va="bottom", fontsize=9.5,
    )

# Legend via proxy artists
from matplotlib.patches import Patch
ax.legend(
    handles=[
        Patch(color=UPSTATE_COLOR, label="Upstate / Lower Hudson Zones"),
        Patch(color=POCKET_COLOR, label="Downstate Load Pockets (J & K)"),
    ],
    fontsize=10, loc="upper left", framealpha=0.95,
)

# --- Styling ----------------------------------------------------------
ax.set_title(
    "NYISO Annual Energy Demand by Zone (2023)",
    fontsize=14, fontweight="bold", pad=14,
)
ax.set_ylabel("Annual Energy Demand (GWh)", fontsize=12)
ax.set_xlabel("NYISO Zone", fontsize=12)
ax.set_ylim(0, 58000)
ax.grid(True, axis="y", alpha=0.3, linestyle="--")
ax.tick_params(axis="x", labelsize=9.5)

fig.tight_layout()
fig.savefig("zonal_demand.png", dpi=300, bbox_inches="tight")
print("Saved zonal_demand.png")

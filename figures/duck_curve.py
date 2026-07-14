"""
Figure 1 — The NYISO "Duck Curve": Net Load Impact of Solar Penetration
========================================================================
Recreates the modeled duck-curve figure: hourly net load (load minus
solar generation) for increasing solar-penetration scenarios, showing
the midday "belly" (12:00-16:00) and the steep evening "neck" ramp
(17:00-20:00) that storage must address.

The curves are illustrative models (not measured data): a typical NYISO
summer-day load shape with a Gaussian solar-production profile removed,
scaled per scenario. Magnitudes are chosen to reflect NYISO-scale
conditions (system load in the 14-24 GW range).

Output: duck_curve.png (300 dpi)
"""

import numpy as np
import matplotlib.pyplot as plt

# ----------------------------------------------------------------------
# Model
# ----------------------------------------------------------------------
hours = np.linspace(0, 23, 500)

def base_load(h):
    """Typical NYISO summer weekday load shape (GW).

    Overnight minimum ~14 GW, morning rise, sustained afternoon demand,
    evening peak ~22 GW around 18:00-19:00.
    """
    overnight = 14.0
    morning = 4.5 * np.exp(-((h - 12.0) / 6.0) ** 2)      # broad daytime hump
    evening = 4.0 * np.exp(-((h - 18.5) / 2.6) ** 2)      # evening peak
    return overnight + morning + evening

def solar_profile(h, peak_gw):
    """Solar production (GW): Gaussian centred on solar noon (~13:00)."""
    return peak_gw * np.exp(-((h - 13.0) / 3.2) ** 2)

# Scenario definitions: label, installed-solar effect on net load (GW peak)
scenarios = [
    ("Traditional Load (No Solar)", 0.0, "#1a1a2e", 2.8),
    ("2020 (Low Solar)",            2.0, "#4c72b0", 2.0),
    ("2025 (Moderate Solar)",       5.0, "#dd8452", 2.0),
    ("2030 (High Solar - CLCPA)",   9.0, "#c44e52", 2.4),
]

# ----------------------------------------------------------------------
# Plot
# ----------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(11, 6.5))

for label, solar_peak, color, lw in scenarios:
    net = base_load(hours) - solar_profile(hours, solar_peak)
    ax.plot(hours, net, label=label, color=color, linewidth=lw)

# --- Annotations: the belly and the neck ------------------------------
net_2030 = base_load(hours) - solar_profile(hours, 9.0)

# Belly: minimum of the 2030 curve (midday solar peak)
belly_idx = np.argmin(np.abs(hours - 13.0))
ax.annotate(
    "The Belly\n(Solar Peak)",
    xy=(13.0, net_2030[belly_idx]),
    xytext=(9.0, 11.0),
    fontsize=11, fontweight="bold", color="#c44e52",
    ha="center",
    arrowprops=dict(arrowstyle="->", color="#c44e52", lw=1.6),
)

# Neck: steep evening ramp on the 2030 curve
neck_idx = np.argmin(np.abs(hours - 18.2))
ax.annotate(
    "The Neck\n(Evening Ramp)",
    xy=(18.2, net_2030[neck_idx]),
    xytext=(20.0, 14.5),
    fontsize=11, fontweight="bold", color="#1a1a2e",
    ha="center",
    arrowprops=dict(arrowstyle="->", color="#1a1a2e", lw=1.6),
)

# --- Styling ----------------------------------------------------------
ax.set_title(
    'The NYISO "Duck Curve": Net Load Impact of Solar Penetration',
    fontsize=14, fontweight="bold", pad=14,
)
ax.set_xlabel("Hour of Day", fontsize=12)
ax.set_ylabel("Net Load (GW)", fontsize=12)
ax.set_xlim(0, 23)
ax.set_xticks(range(0, 24, 2))
ax.set_ylim(9, 24)
ax.grid(True, alpha=0.3, linestyle="--")
ax.legend(loc="lower left", fontsize=10, framealpha=0.95)

fig.tight_layout()
fig.savefig("duck_curve.png", dpi=300, bbox_inches="tight")
print("Saved duck_curve.png")

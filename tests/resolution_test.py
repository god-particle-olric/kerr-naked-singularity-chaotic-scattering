import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), "..", "src"))

import numpy as np
import matplotlib.pyplot as plt
from scan import scan_parameter_space

a = 1.1
E_values = np.linspace(1, 2, 25)
L_values_low = np.linspace(0.5, 3.0, 25)
L_values_high = np.linspace(0.5, 3.0, 60)
E_values_high = np.linspace(1, 2, 60)

print("Low resolution (25x25) scanning...")
results_low = scan_parameter_space(a, E_values, L_values_low)

print("High resolution (60x60) scanning...")
results_high = scan_parameter_space(a, E_values_high, L_values_high)

fig, axes = plt.subplots(1, 2, figsize=(12, 5))

axes[0].imshow(
    results_low,
    extent=[E_values.min(), E_values.max(), L_values_low.min(), L_values_low.max()],
    origin='lower', aspect='auto'
)
axes[0].set_title("25x25")
axes[0].set_xlabel("E")
axes[0].set_ylabel("L")

im = axes[1].imshow(
    results_high,
    extent=[E_values_high.min(), E_values_high.max(), L_values_high.min(), L_values_high.max()],
    origin='lower', aspect='auto'
)
axes[1].set_title("60x60")
axes[1].set_xlabel("E")

fig.colorbar(im, ax=axes[1], label="chi")
plt.tight_layout()
plt.savefig(os.path.join(os.path.dirname(__file__), "..", "results", "resolution_comparison.png"), dpi=150)
print("Saved resolution_comparison.png")
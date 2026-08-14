import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), "..", "src"))

import numpy as np
import matplotlib.pyplot as plt
from scan import scan_parameter_space

E_values = np.linspace(1, 1.2, 50)
L_values = np.linspace(0.82, 0.85, 50)   # kritik L'ye çok yakın, dar bir pencere

a_values = [1.1, 1.5, 2.0]

fig, axes = plt.subplots(1, 3, figsize=(15, 5))

for idx, a in enumerate(a_values):
    results = scan_parameter_space(a, E_values, L_values)

    im = axes[idx].imshow(
        results,
        extent=[E_values.min(), E_values.max(), L_values.min(), L_values.max()],
        origin='lower',
        aspect='auto'
    )
    axes[idx].set_xlabel("E")
    axes[idx].set_ylabel("L")
    axes[idx].set_title(f"a={a}")
    fig.colorbar(im, ax=axes[idx], label="chi")

plt.tight_layout()
plt.show()
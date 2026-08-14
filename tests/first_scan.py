import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), "..", "src"))

import numpy as np
import matplotlib.pyplot as plt
from scan import scan_parameter_space, compute_sensitivity_map

a = 1.005
E_values = np.linspace(1.0, 1.03, 15)
L_values = np.linspace(0.82, 0.85, 15)

results = scan_parameter_space(a, E_values, L_values)
sensitivity = compute_sensitivity_map(a, E_values, L_values)

plt.imshow(
    results,
    extent=[E_values.min(), E_values.max(), L_values.min(), L_values.max()],
    origin='lower',
    aspect='auto'
)
plt.colorbar(label="Scattering angle (chi)")
plt.xlabel("E")
plt.ylabel("L")
plt.title(f"Kerr Naked Singularity Scattering Map (a={a})")
plt.show()

plt.figure()
plt.imshow(
    sensitivity,
    extent=[E_values.min(), E_values.max(), L_values.min(), L_values.max()],
    origin='lower',
    aspect='auto'
)
plt.colorbar(label="Sensitivity |dchi/dE|")
plt.xlabel("E")
plt.ylabel("L")
plt.title(f"Sensitivity Map (a={a})")
plt.show()
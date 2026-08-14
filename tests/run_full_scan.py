import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), "..", "src"))

import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import fsolve
from geodesics import critical_system
from scan import scan_parameter_space, compute_sensitivity_map, compute_lyapunov_proxy, save_scan

a_values = [1.1, 1.5, 2.0]
E_values = np.linspace(1, 2, 25)

output_dir = os.path.join(os.path.dirname(__file__), "..", "results")
os.makedirs(output_dir, exist_ok=True)

x0_guess, L0_guess = 0.3, 0.9  # ilk a için başlangıç tahmini; sonraki a'lar bir öncekinin sonucunu kullanır

for a in a_values:
    x_c, L_c = fsolve(critical_system, x0=[x0_guess, L0_guess], args=(1, a))
    x0_guess, L0_guess = x_c, L_c  # zincirleme: bir sonraki a için bu sonucu başlangıç yap
    L_values = np.linspace(max(0.05, L_c * 0.55), L_c * 3.2, 25)

    print(f"Scanning a={a} (L_crit~{L_c:.3f}) ...")
    results = scan_parameter_space(a, E_values, L_values)
    save_scan(os.path.join(output_dir, f"scan_a{a}.npz"), results, E_values, L_values, a)

    plt.figure()
    plt.imshow(results, extent=[E_values.min(), E_values.max(), L_values.min(), L_values.max()],
               origin='lower', aspect='auto')
    plt.colorbar(label="chi"); plt.xlabel("E"); plt.ylabel("L")
    plt.title(f"Scattering Map (a={a})")
    plt.savefig(os.path.join(output_dir, f"scan_a{a}.png"), dpi=150)
    plt.close()

    print(f"Computing sensitivity map for a={a} ...")
    sensitivity = compute_sensitivity_map(a, E_values, L_values)
    save_scan(os.path.join(output_dir, f"sensitivity_a{a}.npz"), sensitivity, E_values, L_values, a)

    plt.figure()
    plt.imshow(sensitivity, extent=[E_values.min(), E_values.max(), L_values.min(), L_values.max()],
               origin='lower', aspect='auto')
    plt.colorbar(label="|dchi/dE|"); plt.xlabel("E"); plt.ylabel("L")
    plt.title(f"Sensitivity Map (a={a})")
    plt.savefig(os.path.join(output_dir, f"sensitivity_a{a}.png"), dpi=150)
    plt.close()

    print(f"Computing Lyapunov proxy for a={a} ...")
    proxy = compute_lyapunov_proxy(a, E_values, L_values)
    save_scan(os.path.join(output_dir, f"lyapunov_a{a}.npz"), proxy, E_values, L_values, a)

    plt.figure()
    plt.imshow(proxy, extent=[E_values.min(), E_values.max(), L_values.min(), L_values.max()],
               origin='lower', aspect='auto')
    plt.colorbar(label="log|dchi/dE|"); plt.xlabel("E"); plt.ylabel("L")
    plt.title(f"Lyapunov-proxy Map (a={a})")
    plt.savefig(os.path.join(output_dir, f"lyapunov_a{a}.png"), dpi=150)
    plt.close()

    print(f"Saved all maps for a={a}")

print("All scans complete.")
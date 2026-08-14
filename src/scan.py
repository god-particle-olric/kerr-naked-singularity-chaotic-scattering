import numpy as np
from geodesics import compute_scattering_angle


def scan_parameter_space(a, E_values, L_values):
    """
    Scans the (E, L) parameter space for a fixed Kerr spin parameter a,
    computing the scattering angle chi at each grid point.

    Returns a 2D array of shape (len(L_values), len(E_values)),
    with np.nan at points where the particle falls into the singularity.
    """
    results = np.zeros((len(L_values), len(E_values)))

    for i, L in enumerate(L_values):
        for j, E in enumerate(E_values):
            chi = compute_scattering_angle(a, E, L)
            if chi is None:
                results[i, j] = np.nan
            else:
                results[i, j] = chi

    return results


def compute_sensitivity_map(a, E_values, L_values, delta=0.001):
    """
    Computes a sensitivity map: |chi(E+delta, L) - chi(E, L)| at each
    grid point, as a simple indicator of chaotic/sensitive regions.
    """
    sensitivity = np.zeros((len(L_values), len(E_values)))

    for i, L in enumerate(L_values):
        for j, E in enumerate(E_values):
            chi1 = compute_scattering_angle(a, E, L)
            chi2 = compute_scattering_angle(a, E + delta, L)

            if chi1 is None or chi2 is None:
                sensitivity[i, j] = np.nan
            else:
                sensitivity[i, j] = abs(chi2 - chi1)

    return sensitivity

def save_scan(filepath, results, E_values, L_values, a):
    """
    Saves a scan result together with its E/L axis values and a,
    so it can be reloaded and plotted with correct axis labels later.
    """
    np.savez(filepath, results=results, E_values=E_values, L_values=L_values, a=a)


def load_scan(filepath):
    """Loads a scan saved with save_scan. Returns (results, E_values, L_values, a)."""
    data = np.load(filepath)
    return data["results"], data["E_values"], data["L_values"], float(data["a"])


def compute_lyapunov_proxy(a, E_values, L_values, delta=0.001):
    """
    A lightweight chaos indicator (NOT a rigorous Lyapunov calculation):
    proxy = log( |chi(E+delta,L) - chi(E,L)| / delta )
    """
    proxy = np.zeros((len(L_values), len(E_values)))
    for i, L in enumerate(L_values):
        for j, E in enumerate(E_values):
            chi1 = compute_scattering_angle(a, E, L)
            chi2 = compute_scattering_angle(a, E + delta, L)
            if chi1 is None or chi2 is None:
                proxy[i, j] = np.nan
            else:
                diff = abs(chi2 - chi1) / delta
                proxy[i, j] = np.log(diff) if diff > 0 else np.nan
    return proxy
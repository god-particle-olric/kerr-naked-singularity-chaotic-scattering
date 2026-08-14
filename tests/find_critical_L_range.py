import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), "..", "src"))

from scipy.optimize import fsolve
from geodesics import critical_system

# Farklı a değerleri için farklı başlangıç tahminleri gerekebilir, emin değilim
guesses = {
    1.1: [0.3, 0.9],
    1.5: [0.3, 0.9],
    2.0: [0.5, 1.8],
}

E = 1

for a, x0 in guesses.items():
    x_c, L_c = fsolve(critical_system, x0=x0, args=(E, a))
    print(f"a={a}: critical L = {L_c:.4f}, turning point r = {x_c:.4f}")
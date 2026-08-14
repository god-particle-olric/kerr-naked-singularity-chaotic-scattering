import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), "..", "src"))

from scipy.optimize import fsolve
from geodesics import critical_system, critical_L_closed_form

alpha = 1.005
E = 1

x_c_numeric, L_c_numeric = fsolve(critical_system, x0=[0.3, 0.9], args=(E, alpha))
print(f"Numeric (fsolve): x_c={x_c_numeric:.4f}, L_c={L_c_numeric:.4f}")

print()
print("Closed-form branches:")
branches = critical_L_closed_form(alpha)
for name, (x_c, L_c) in branches.items():
    print(f"  {name}: x_c={x_c}, L_c={L_c}")
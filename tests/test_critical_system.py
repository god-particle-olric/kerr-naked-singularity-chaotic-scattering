import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), "..", "src"))

from geodesics import critical_system
from scipy.optimize import fsolve

E = 1
alpha = 1.005

x_c, L_c = fsolve(critical_system, x0=[0.3, 0.85], args=(E, alpha))
print("x_c:", x_c)
print("L_c:", L_c)
import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), "..", "src"))

from geodesics import R
from scipy.optimize import brentq

# Cross-check against Patil & Joshi (2011), Figure 2
# a=1.005, E=1, L=0.9 -> expected turning point r ~ 0.37

a = 1.005
E = 1
L = 0.9

turning_point = brentq(R, 0.3, 0.5, args=(a, E, L))
print("Turning point:", turning_point)
print("Expected: approximately 0.37")
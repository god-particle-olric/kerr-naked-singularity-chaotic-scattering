import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), "..", "src"))

from geodesics import compute_scattering_angle

a = 1.005
E = 1

print("L=0.90:", compute_scattering_angle(a, E, 0.90))  # beklenen ~61.21
print("L=0.91:", compute_scattering_angle(a, E, 0.91))  # beklenen ~60.01
print("L=3.00:", compute_scattering_angle(a, E, 3.00))  # beklenen ~2.85
print("L=0.10:", compute_scattering_angle(a, E, 0.10))  # beklenen None (tekilliğe düşer)
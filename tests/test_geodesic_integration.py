import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), "..", "src"))

import numpy as np
from scipy.integrate import solve_ivp
from geodesics import make_geodesic_functions

a = 1.005
E = 1
L = 0.91

r0 = 5.0
phi0 = 0.0
r_max = 50.0

rhs_in, turning_event, _ = make_geodesic_functions(a, E, L, -1, r_max)

solution_in = solve_ivp(
    rhs_in, [0, 100], [r0, phi0],
    events=turning_event
)

r_turn = solution_in.y[0][-1]
phi_turn = solution_in.y[1][-1]

print("Turning point r:", r_turn)
print("Phi at turning point:", phi_turn)

epsilon = 1e-6
r_start_out = r_turn + epsilon

rhs_out, _, escape_event = make_geodesic_functions(a, E, L, 1, r_max)

solution_out = solve_ivp(
    rhs_out, [0, 200], [r_start_out, phi_turn],
    events=escape_event
)

phi_final = solution_out.y[1][-1]
delta_phi = phi_final - phi0
chi = delta_phi - np.pi

print("phi_final:", phi_final)
print("delta_phi:", delta_phi)
print("Scattering angle (chi):", chi)
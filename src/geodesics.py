import numpy as np
from scipy.optimize import brentq
from scipy.integrate import solve_ivp


def R(r, a, E, L):
    """
    Radial effective potential term for equatorial Kerr geodesics.
    Source: Patil & Joshi (2011), arXiv:1103.1082, Eq. (5).
    Units: c = G = M = 1.

    dr/dtau = ± sqrt(R(r, a, E, L))
    Turning points occur where R(r) = 0.
    """
    term1 = E**2 - 1
    term2 = 2 / r
    term3 = (L**2 - a**2 * (E**2 - 1)) / r**2
    term4 = 2 * (L - a * E)**2 / r**3
    return term1 + term2 - term3 + term4


# formül çok uzun olduğu için hata yapmamak amacıyla parçalara ayırdım
def Delta(x, alpha):
    return x**2 - 2*x + alpha**2


def F(x, E, L, alpha):
    A = E * (x**2 + alpha**2) - alpha * L
    B = x**2 + (L - alpha * E)**2
    return A**2 - Delta(x, alpha) * B


def Fprime(x, E, L, alpha):
    A = E * (x**2 + alpha**2) - alpha * L
    B = x**2 + (L - alpha * E)**2
    return 4*E*x*A - 2*(x-1)*B - 2*x*Delta(x, alpha)


def critical_system(vars, E, alpha):
    x, L = vars
    return [F(x, E, L, alpha), Fprime(x, E, L, alpha)]


def U_phi(r, a, E, L):
    delta_val = r**2 + a**2 - 2*r
    T = E * (r**2 + a**2) - L*a
    return (1/r**2) * ((L - a*E) + (a*T/delta_val))


def make_geodesic_functions(a, E, L, sign, r_max, r_min=1e-3):
   
    def rhs(tau, state):
        r, phi = state
        R_value = R(r, a, E, L)
        R_safe = max(R_value, 0)
        dr = sign * np.sqrt(R_safe)
        dphi = U_phi(r, a, E, L)
        return [dr, dphi]

    def turning_point_event(tau, state):
        r, phi = state
        return R(r, a, E, L)
    turning_point_event.terminal = True
    turning_point_event.direction = -1

    def escape_event(tau, state):
        r, phi = state
        return r - r_max
    escape_event.terminal = True
    escape_event.direction = 1

    def singularity_event(tau, state):
        r, phi = state
        return r - r_min
    singularity_event.terminal = True
    singularity_event.direction = -1

    return rhs, turning_point_event, escape_event, singularity_event


def compute_scattering_angle(a, E, L, r0=5.0, r_max=50.0, epsilon=1e-6):
    """
    Computes the scattering angle chi for a single (a, E, L) combination.
    Returns None if the particle has no turning point (falls into the singularity).
    """
    phi0 = 0.0

    rhs_in, turning_event, _, singularity_event = make_geodesic_functions(a, E, L, -1, r_max)
    solution_in = solve_ivp(rhs_in, [0, 200], [r0, phi0], events=[turning_event, singularity_event])

    if len(solution_in.t_events[1]) > 0:
        # tekilliğe düştü (turning point değil)
        return None

    if len(solution_in.t_events[0]) == 0:
        return None

    r_turn = solution_in.y[0][-1]
    phi_turn = solution_in.y[1][-1]

    r_start_out = r_turn + epsilon
    rhs_out, _, escape_event, _ = make_geodesic_functions(a, E, L, 1, r_max)
    solution_out = solve_ivp(rhs_out, [0, 200], [r_start_out, phi_turn], events=escape_event)

    phi_final = solution_out.y[1][-1]
    delta_phi = phi_final - phi0
    chi = delta_phi - np.pi
    return chi

def compute_sensitivity(a, E, L, delta=1e-3):
    """
    Estimates sensitivity to initial conditions by comparing the
    scattering angle at (E, L) with a slightly perturbed neighbor (E, L+delta).
    Returns None if either point has no valid scattering angle.
    """
    chi1 = compute_scattering_angle(a, E, L)
    chi2 = compute_scattering_angle(a, E, L + delta)

    if chi1 is None or chi2 is None:
        return None

    return abs(chi2 - chi1)
def critical_L_closed_form(alpha):
   """
    Closed-form critical (x_c, L_c) pairs from the marginally-bound
    (E=1) critical system, for cross-checking the fsolve-based
    numerical solution (critical_system).

    Returns a dictionary with four branches: prograde/retrograde,
    inner/outer. For alpha > 1 (naked singularity regime), the
    prograde formulas involve sqrt(1-alpha), which is complex
    (unphysical) -- confirmed numerically for alpha=1.005.

    The retrograde_inner branch matches the fsolve solution of
    critical_system to within numerical precision (verified for
    alpha=1.005: x_c=0.1730, L_c=0.8320), confirming this is the
    physically relevant branch for the naked-singularity retrograde
    scattering scenario studied in this project.
    """
def critical_L_closed_form(alpha):
   
    branches = {}

    sqrt_term_prograde = np.sqrt(1 - alpha, dtype=complex)
    branches["prograde_outer"] = (
        2 - alpha + 2 * sqrt_term_prograde,
        2 + 2 * sqrt_term_prograde,
    )
    branches["prograde_inner"] = (
        2 - alpha - 2 * sqrt_term_prograde,
        2 - 2 * sqrt_term_prograde,
    )
 
    sqrt_term_retrograde = np.sqrt(1 + alpha)
    branches["retrograde_outer"] = (
        2 + alpha + 2 * sqrt_term_retrograde,
        -2 - 2 * sqrt_term_retrograde,
    )
    branches["retrograde_inner"] = (
        2 + alpha - 2 * sqrt_term_retrograde,
        -2 + 2 * sqrt_term_retrograde,
    )

    return branches
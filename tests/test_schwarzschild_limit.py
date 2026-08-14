import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), "..", "src"))

from geodesics import R

def R_schwarzschild(r, E, L):
    """Direct Schwarzschild radial equation (a=0), for cross-checking."""
    return E**2 - 1 + 2/r - L**2/r**2 + 2*L**2/r**3


def test_kerr_reduces_to_schwarzschild():
    r_test = 5.0
    E_test = 0.95
    L_test = 3.0

    kerr_result = R(r_test, 0, E_test, L_test)
    schwarzschild_result = R_schwarzschild(r_test, E_test, L_test)

    difference = abs(kerr_result - schwarzschild_result)
    assert difference < 1e-10, f"Mismatch: {difference}"
    print("PASSED: Kerr R(r,a=0) matches Schwarzschild R(r). Diff =", difference)


if __name__ == "__main__":
    test_kerr_reduces_to_schwarzschild()
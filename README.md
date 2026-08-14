# Parameter Space Characterization of Chaotic Scattering Maps in Ultra-Spinning (a > M) Kerr Geometry

An open-source Python analysis package that systematically maps where and
how the scattering angle of geodesic particles around a naked Kerr
singularity (a > M) becomes chaotic across the (E, L) parameter space.

## Motivation

In the Kerr metric, when the spin parameter a exceeds the mass parameter M,
the event horizon disappears and the singularity becomes "naked." In this
regime, geodesics behave qualitatively differently from the black hole
case. This project systematically maps the parameter region in which the
scattering angle's sensitivity to initial conditions becomes chaotic.

Reference: Patil & Joshi (2011), "Kerr Naked Singularities as Particle
Accelerators", [arXiv:1103.1082](https://arxiv.org/abs/1103.1082)

## Installation
```bash
pip install -r requirements.txt
```

## Usage
For a step-by-step, annotated walkthrough of the main components:
```bash
jupyter notebook notebook.ipynb
```

To run a systematic scan (across multiple `a` values):
```bash
python tests/run_full_scan.py
```
This saves scattering-angle and sensitivity maps to the `results/`
directory, both as raw data (`.npy`) and as images (`.png`).

## Project Structure
src/
├── geodesics.py -- effective potential, critical system, geodesic integration
└── scan.py -- E-L parameter space scanning, sensitivity map

tests/
├── test_*.py -- validation tests
├── find_critical_L_range.py
└── run_full_scan.py -- main production script

results/ -- generated maps (.npy + .png)
notebook.ipynb -- annotated summary
## Validation

The code has been validated through three independent methods:
1. The effective potential and critical angular momentum have been
   cross-checked against the numerical values in Patil & Joshi (2011),
   Figure 2.
2. The critical system has been solved both numerically
   (`scipy.optimize.fsolve`) and via a closed-form analytic expression;
   the two results agree.
3. The general Kerr formulation algebraically reduces to the known
   Schwarzschild equation in the a=0 limit (difference < 1e-10).

## Method

- The radial equation R(r; a, E, L) is numerically integrated with
  `scipy.integrate.solve_ivp` (ingoing + outgoing phases).
- Turning points are found with `scipy.optimize.brentq`.
- The scattering angle is computed as χ = Δφ - π.
- Sensitivity indicator: the neighboring-point difference
  |χ(E+δ,L) - χ(E,L)|.

## Interactive Web Tool

Open `web/kerr_scattering_explorer.html` in any browser to adjust E, L,
and a with sliders and see the particle's trajectory and scattering angle
update live. No installation required.

Note: for speed, this tool uses a simplified integrator; for authoritative
scientific results, see the validated Python package under `src/`.

## License

MIT License — see [LICENSE](LICENSE)

## Author

Sena Yarar ([@god-particle-olric](https://github.com/god-particle-olric))

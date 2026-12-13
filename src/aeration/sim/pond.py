"""Lumped dissolved-oxygen model with saturating oxygen transfer.

Implements Eq. (1)-(3) of the article:

    C(k+1) = C(k) + dt * [ u(k) + k*(Csat - C(k)) + (eta/V)*p0*(1-exp(-p/p0)) ]

where u(k) is the exogenous bracket (photosynthesis minus respiration minus
feeding), k the reaeration coefficient, eta the oxygen transfer coefficient,
p0 the transfer half-power and p the aeration power.
"""

from dataclasses import dataclass
from math import exp


@dataclass
class PondParams:
    """Parameters of one pond. Units are those of Table `tab:units`."""

    V: float = 1000.0        # m^3
    A: float = 500.0         # m^2
    p_max: float = 2.0       # kW
    k: float = 0.05          # 1/h
    eta: float = 2000.0      # g/kWh
    p0: float = 1.0          # kW
    rho: float = 0.3         # mg/L/h
    C_sat: float = 8.5       # mg/L
    do_min: float = 5.0      # mg/L
    floor: float = 0.25      # kW


def transfer(p: float, p0: float) -> float:
    """Saturating oxygen transfer phi(p) = p0 * (1 - exp(-p/p0))."""
    return p0 * (1.0 - exp(-p / p0))


def do_step(C: float, p: float, prm: PondParams, dt: float,
            u: float | None = None) -> float:
    """One forward-Euler step of the lumped DO balance.

    `u` is the exogenous bracket (photosynthesis minus respiration minus
    feeding). When it is omitted, the biological sink -rho is used, which is
    the night condition the article studies.
    """
    if u is None:
        u = -prm.rho
    return C + dt * (u + prm.k * (prm.C_sat - C) + (prm.eta / prm.V) * transfer(p, prm.p0))


def predict(C0: float, p: float, prm: PondParams, horizon: float, dt: float,
            u: float | None = None) -> float:
    """Predicted DO at the end of the horizon for a constant power p."""
    C = C0
    n = int(round(horizon / dt))
    for _ in range(n):
        C = do_step(C, p, prm, dt, u)
    return C


def do_derivative(p: float, prm: PondParams, horizon: float, dt: float) -> float:
    """Marginal effect of power on the end-of-horizon DO (positive, decreasing)."""
    n = int(round(horizon / dt))
    a = 1.0 - dt * prm.k
    if abs(1.0 - a) < 1e-12:
        D = dt * prm.eta * n / prm.V
    else:
        D = (dt * prm.eta / prm.V) * (1.0 - a ** n) / (1.0 - a)
    return D * exp(-p / prm.p0)


def is_concave(prm: PondParams, horizon: float = 8.0, dt: float = 1.0 / 12.0,
               n: int = 50) -> bool:
    """Numerical check: DO(p) is concave, i.e. second differences are <= 0."""
    step = prm.p_max / n
    vals = [predict(prm.C_sat, i * step, prm, horizon, dt) for i in range(n + 1)]
    return all(vals[i + 1] - 2 * vals[i] + vals[i - 1] <= 1e-9 for i in range(1, n))

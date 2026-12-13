"""Performance metrics: loss, efficiency pairs and fairness."""

from typing import Sequence

from ..agents.utility import UtilityParams, deficit
from ..sim.pond import PondParams, predict


def loss(powers: Sequence[float], ponds: Sequence[PondParams],
         utilities: Sequence[UtilityParams], states: Sequence[float],
         horizon: float, dt: float, exogenous: Sequence[float] | None = None) -> float:
    """L(p) of Eq. (7): total value destroyed relative to an ideal pond."""
    u = exogenous or [None] * len(ponds)
    total = 0.0
    for p, prm, up, C0, ui in zip(powers, ponds, utilities, states, u):
        do_hat = predict(C0, p, prm, horizon, dt, ui)
        d = deficit(do_hat, prm.do_min)
        total += up.kappa * up.weight * d * d + up.c * up.H * p
    return total


def jain(x: Sequence[float]) -> float:
    """Jain fairness index over non-negative allocations, Eq. (14)."""
    if not x:
        raise ValueError("empty vector")
    if any(v < 0 for v in x):
        raise ValueError("allocations must be non-negative")
    s = sum(x)
    s2 = sum(v * v for v in x)
    if s2 == 0:
        return 1.0
    return (s * s) / (len(x) * s2)


def satisfaction_jain(powers: Sequence[float], pmax: Sequence[float]) -> float:
    """Fairness on the normalised satisfaction s_i = p_i / p_i^max."""
    return jain([p / m if m > 0 else 0.0 for p, m in zip(powers, pmax)])


def violation_ticks(profile_history: Sequence[Sequence[float]], p_gen: float) -> int:
    return sum(1 for profile in profile_history if sum(profile) > p_gen + 1e-9)


def max_overshoot(profile_history: Sequence[Sequence[float]], p_gen: float) -> float:
    return max([max(0.0, sum(profile) - p_gen) for profile in profile_history] or [0.0])

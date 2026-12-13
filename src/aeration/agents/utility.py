"""Pond utility and best response (Eq. (4)-(6) of the article)."""

from dataclasses import dataclass
from math import exp

from ..sim.pond import PondParams, predict


@dataclass
class UtilityParams:
    kappa: float = 5.0     # currency per (mg/L)^2
    c: float = 0.35        # currency per kWh
    H: float = 8.0         # h
    eps: float = 1e-3      # regularisation
    weight: float = 1.0    # w_i

    def __post_init__(self):
        if self.kappa <= 0 or self.c <= 0 or self.eps < 0:
            raise ValueError("kappa, c must be > 0 and eps >= 0")


def deficit(do_hat: float, do_min: float) -> float:
    return max(0.0, do_min - do_hat)


def utility(p: float, prm: PondParams, up: UtilityParams, C0: float,
            horizon: float, dt: float, u: float | None = None) -> float:
    """U_i(p) = -kappa*w*[DOmin - DOhat]_+^2 - c*H*p - (eps/2)p^2."""
    do_hat = predict(C0, p, prm, horizon, dt, u)
    d = deficit(do_hat, prm.do_min)
    return -up.kappa * up.weight * d * d - up.c * up.H * p - 0.5 * up.eps * p * p


def marginal(p: float, prm: PondParams, up: UtilityParams, C0: float,
             horizon: float, dt: float, u: float | None = None) -> float:
    """Marginal utility U_i'(p), used by the contract net bid."""
    h = 1e-4
    lo = max(0.0, p - h)
    hi = min(prm.p_max, p + h)
    if hi <= lo:
        return 0.0
    return (utility(hi, prm, up, C0, horizon, dt, u)
            - utility(lo, prm, up, C0, horizon, dt, u)) / (hi - lo)


def best_response(lam: float, prm: PondParams, up: UtilityParams, C0: float,
                  horizon: float, dt: float, u: float | None = None,
                  iters: int = 60) -> float:
    """argmax_{0<=p<=pmax} [U_i(p) - lam*p], by golden-section search.

    U_i is concave, so the objective is unimodal and the search is exact up
    to the interval width.
    """
    lo, hi = 0.0, prm.p_max
    phi = (5 ** 0.5 - 1) / 2
    a, b = hi - phi * (hi - lo), lo + phi * (hi - lo)

    def obj(p):
        return utility(p, prm, up, C0, horizon, dt, u) - lam * p

    fa, fb = obj(a), obj(b)
    for _ in range(iters):
        if fa < fb:
            lo, a, fa = a, b, fb
            b = lo + phi * (hi - lo)
            fb = obj(b)
        else:
            hi, b, fb = b, a, fa
            a = hi - phi * (hi - lo)
            fa = obj(a)
    return max(0.0, min(prm.p_max, 0.5 * (lo + hi)))

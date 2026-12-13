"""Value-weighted feasibility guard, Eq. (15) of the article.

    Pi_P(p) = argmin_{x in P} sum_i (w_i/2) (x_i - p_i)^2

whose solution is x_i(theta) = clamp(p_i - theta/w_i, 0, p_i^max), with theta
found by bisection so that sum_i x_i = P_gen.
"""

from typing import Sequence


def _x_given_theta(p, w, pmax, theta):
    return [min(pmax[i], max(0.0, p[i] - theta / w[i])) for i in range(len(p))]


def weighted_projection(p: Sequence[float], w: Sequence[float],
                        pmax: Sequence[float], p_gen: float,
                        tol: float = 1e-9, max_iter: int = 200):
    """Return (x, theta, iterations).

    If the profile is already feasible the projection is the identity and
    theta = 0. Otherwise theta is the unique root of the monotone map
    g(theta) = sum_i clamp(p_i - theta/w_i).
    """
    n = len(p)
    if len(w) != n or len(pmax) != n:
        raise ValueError("p, w and pmax must have the same length")
    if any(wi <= 0 for wi in w):
        raise ValueError("weights must be strictly positive")

    clipped = [min(p[i], pmax[i]) for i in range(n)]
    if sum(clipped) <= p_gen:
        return clipped, 0.0, 0

    lo, hi = 0.0, max(w[i] * clipped[i] for i in range(n))
    it = 0
    for it in range(1, max_iter + 1):
        mid = 0.5 * (lo + hi)
        total = sum(_x_given_theta(clipped, w, pmax, mid))
        if total > p_gen:
            lo = mid
        else:
            hi = mid
        if hi - lo <= tol:
            break
    theta = 0.5 * (lo + hi)
    x = _x_given_theta(clipped, w, pmax, theta)
    # enforce the budget exactly against floating-point drift
    excess = sum(x) - p_gen
    if excess > 0:
        scale = p_gen / sum(x)
        x = [xi * scale for xi in x]
    return x, theta, it


def euclidean_projection(p, pmax, p_gen, tol=1e-9):
    """Equal-weight special case: reduces to the Euclidean projection."""
    x, _, _ = weighted_projection(p, [1.0] * len(p), pmax, p_gen, tol)
    return x

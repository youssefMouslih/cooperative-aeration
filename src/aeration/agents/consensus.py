"""Leader-based price consensus (Algorithm 1), in process."""

from dataclasses import dataclass, field
from typing import Dict, List, Sequence

from ..agents.guard import weighted_projection
from ..agents.utility import UtilityParams, best_response


@dataclass
class ConsensusResult:
    lam: float
    requests: List[float]
    grant: List[float]
    epochs: int
    residual: float
    converged: bool
    trace: List[Dict] = field(default_factory=list)


def best_responses(lam: float, ponds: Sequence, utilities: Sequence[UtilityParams],
                   states: Sequence[float], horizon: float, dt: float,
                   exogenous: Sequence[float] | None = None) -> List[float]:
    u = exogenous or [None] * len(ponds)
    return [best_response(lam, prm, up, C0, horizon, dt, ui)
            for prm, up, C0, ui in zip(ponds, utilities, states, u)]


def consensus(ponds: Sequence, utilities: Sequence[UtilityParams],
              states: Sequence[float], p_gen: float, horizon: float = 8.0,
              dt: float = 1.0 / 12.0, rho0: float = 0.05, k_max: int = 30,
              eps_p: float = 1e-3, eps_lam: float = 1e-4,
              weights: Sequence[float] | None = None,
              exogenous: Sequence[float] | None = None) -> ConsensusResult:
    """Run projected dual ascent with a diminishing step rho_k = rho0/(k+1)."""
    n = len(ponds)
    w = list(weights) if weights else [1.0] * n
    pmax = [prm.p_max for prm in ponds]
    lam = utilities[0].c
    lam_prev = lam
    requests: List[float] = [0.0] * n
    trace = []
    converged = False
    epochs = 0
    for k in range(k_max):
        epochs = k + 1
        requests = best_responses(lam, ponds, utilities, states, horizon, dt, exogenous)
        residual = sum(requests) - p_gen
        lam_new = max(0.0, lam + (rho0 / (k + 1)) * residual)
        trace.append({"k": k, "lambda": lam, "residual": residual,
                      "requests": list(requests)})
        converged = abs(residual) <= eps_p and abs(lam_new - lam) <= eps_lam
        lam_prev, lam = lam, lam_new
        if converged:
            break
    grant, theta, _ = weighted_projection(requests, w, pmax, p_gen)
    return ConsensusResult(lam=lam, requests=requests, grant=grant, epochs=epochs,
                           residual=sum(requests) - p_gen, converged=converged,
                           trace=trace)

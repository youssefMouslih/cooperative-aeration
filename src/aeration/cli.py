"""Command-line entry point.

Examples
--------
python -m aeration.cli run --regime r7 --nights 1
python -m aeration.cli compare --nights 3
"""

import argparse
import json
from pathlib import Path

from .agents.consensus import consensus
from .agents.guard import weighted_projection
from .agents.lease import Ledger
from .agents.utility import UtilityParams
from .eval.metrics import jain, loss, max_overshoot
from .sim.pond import PondParams, predict


def build_farm(n: int = 8, p_max: float = 2.0):
    ponds = [PondParams(V=1000.0, A=500.0, p_max=p_max, floor=0.1) for _ in range(n)]
    utils = [UtilityParams(weight=1.0 + 0.1 * i) for i in range(n)]
    states = [1.0] * n
    return ponds, utils, states


def run(regime: str = "r7", nights: int = 1, p_gen: float = 1.2) -> dict:
    ponds, utils, states = build_farm()
    horizon, dt = 8.0, 1.0 / 12.0
    if regime in ("r1", "r2", "r3"):
        profile = [p.floor for p in ponds]
        grant, _, _ = weighted_projection(profile, [u.weight for u in utils],
                                          [p.p_max for p in ponds], p_gen)
        return {"regime": regime, "epochs": 0,
                "loss": round(loss(grant, ponds, utils, states, horizon, dt), 3),
                "jain": round(jain(grant), 3),
                "overshoot": max_overshoot([grant], p_gen)}
    res = consensus(ponds, utils, states, p_gen, horizon, dt,
                    weights=[u.weight for u in utils])
    ledger = Ledger(p_gen, {f"pond{i}": p.floor for i, p in enumerate(ponds)})
    for i, g in enumerate(res.grant):
        ledger.issue(f"pond{i}", 0, g, ttl=3.0)
    actuated = [ledger.actuated(f"pond{i}") for i in range(len(ponds))]
    return {
        "regime": regime,
        "epochs": res.epochs,
        "converged": res.converged,
        "loss": round(loss(actuated, ponds, utils, states, horizon, dt), 3),
        "jain": round(jain(actuated), 3),
        "overshoot": max_overshoot([actuated], p_gen),
        "lambda": res.lam,
        "do_end": [predict(states[i], actuated[i], ponds[i], horizon, dt)
                   for i in range(len(ponds))],
    }


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="aeration")
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run")
    r.add_argument("--regime", default="r7")
    r.add_argument("--nights", type=int, default=1)
    r.add_argument("--p-gen", type=float, default=1.2)
    r.add_argument("--out", default=None)
    c = sub.add_parser("compare")
    c.add_argument("--nights", type=int, default=1)
    args = ap.parse_args(argv)

    if args.cmd == "run":
        out = run(args.regime, args.nights, args.p_gen)
        print(json.dumps(out, indent=2, default=str))
        if args.out:
            Path(args.out).parent.mkdir(parents=True, exist_ok=True)
            Path(args.out).write_text(json.dumps(out, indent=2, default=str))
    else:
        for regime in ("r1", "r7"):
            print(f"--- {regime}")
            print(json.dumps(run(regime, args.nights), indent=2, default=str))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

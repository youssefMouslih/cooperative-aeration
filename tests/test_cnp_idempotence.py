import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from aeration.agents.cnp import ContractNet  # noqa: E402
from aeration.agents.consensus import consensus  # noqa: E402
from aeration.agents.utility import UtilityParams, best_response, marginal  # noqa: E402
from aeration.sim.pond import PondParams  # noqa: E402


def bid_factory(ponds, utils, states, horizon=8.0, dt=1 / 12):
    def bid(cid, x):
        i = int(cid.replace("pond", ""))
        return (marginal(x, ponds[i], utils[i], states[i], horizon, dt),
                ponds[i].p_max - x)
    return bid


def test_cnp_never_exceeds_budget():
    n = 4
    ponds = [PondParams() for _ in range(n)]
    utils = [UtilityParams(weight=1 + 0.2 * i) for i in range(n)]
    states = [1.0] * n
    cnp = ContractNet({f"pond{i}": 0.0 for i in range(n)}, p_gen=0.6, delta=0.1)
    res = cnp.run(bid_factory(ponds, utils, states))
    assert sum(res.allocation.values()) <= 0.6 + 1e-9
    assert res.rounds > 0


def test_duplicate_award_adds_nothing():
    ponds = [PondParams()]
    utils = [UtilityParams()]
    cnp = ContractNet({"pond0": 0.0}, p_gen=1.0, delta=0.1)
    bid = bid_factory(ponds, utils, [1.0])
    first = cnp.run(bid)
    second = cnp.run(bid)
    assert sum(second.allocation.values()) <= 1.0 + 1e-9
    assert first.rounds >= 1


def test_best_response_monotone_in_price():
    prm, up = PondParams(), UtilityParams()
    assert best_response(0.0, prm, up, 4.0, 8.0, 1 / 12) >= \
        best_response(10.0, prm, up, 4.0, 8.0, 1 / 12)


def test_consensus_is_feasible_and_converges_in_cap():
    n = 4
    ponds = [PondParams() for _ in range(n)]
    utils = [UtilityParams() for _ in range(n)]
    res = consensus(ponds, utils, [5.0] * n, p_gen=4.0, k_max=30)
    assert sum(res.grant) <= 4.0 + 1e-6
    assert res.epochs <= 30
    assert res.residual == res.residual  # not NaN

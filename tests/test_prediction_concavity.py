import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from aeration.sim.pond import PondParams, do_step, predict, is_concave  # noqa: E402


def test_step_reduces_when_power_increases():
    prm = PondParams()
    c0 = 4.0
    low = do_step(c0, 0.0, prm, 1 / 12)
    high = do_step(c0, prm.p_max, prm, 1 / 12)
    assert high > low


def test_prediction_is_concave_and_monotone():
    prm = PondParams()
    assert is_concave(prm)
    xs = [i * prm.p_max / 20 for i in range(21)]
    ys = [predict(6.0, x, prm, 8.0, 1 / 12) for x in xs]
    diffs = [ys[i + 1] - ys[i] for i in range(len(ys) - 1)]
    assert all(d > 0 for d in diffs)
    assert all(diffs[i + 1] <= diffs[i] + 1e-12 for i in range(len(diffs) - 1))


def test_transfer_saturates():
    from aeration.sim.pond import transfer
    prm = PondParams()
    big = transfer(1e6, prm.p0)
    assert big <= prm.p0 + 1e-9          # bounded by p0
    assert transfer(0.0, prm.p0) == 0.0
    d = [transfer(x, prm.p0) for x in (0.5, 1.0, 2.0)]
    assert d[1] - d[0] > d[2] - d[1]     # diminishing returns

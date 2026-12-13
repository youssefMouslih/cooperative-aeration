import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from aeration.agents.guard import euclidean_projection, weighted_projection  # noqa: E402


def test_feasible_profile_is_identity():
    p = [1.0, 2.0, 0.5]
    pmax = [2.0, 2.0, 2.0]
    w = [1.0, 1.0, 1.0]
    x, theta, _ = weighted_projection(p, w, pmax, p_gen=10.0)
    assert x == p
    assert theta == 0.0


def test_sum_is_the_budget_when_binding():
    p = [2.0] * 8
    pmax = [2.0] * 8
    w = [1.0] * 8
    x, theta, _ = weighted_projection(p, w, pmax, p_gen=10.0)
    assert sum(x) == pytest.approx(10.0, abs=1e-6)
    assert theta > 0


def test_high_weight_is_cut_less():
    p = [2.0, 2.0]
    pmax = [2.0, 2.0]
    xt, _, _ = weighted_projection(p, [2.0, 1.0], pmax, p_gen=2.0)
    assert 2.0 - xt[0] < 2.0 - xt[1]


def test_equal_weights_is_euclidean():
    p = [1.5, 0.5, 2.0]
    pmax = [2.0, 2.0, 2.0]
    a, _, _ = weighted_projection(p, [1.0] * 3, pmax, p_gen=2.5)
    b = euclidean_projection(p, pmax, 2.5)
    assert a == pytest.approx(b, abs=1e-6)


def test_guard_never_increases_a_request():
    p = [0.3, 1.9, 0.1]
    x, _, _ = weighted_projection(p, [1.0] * 3, [2.0] * 3, p_gen=1.0)
    assert all(xi <= pi + 1e-12 for xi, pi in zip(x, p))


def test_degenerate_weights_rejected():
    with pytest.raises(ValueError):
        weighted_projection([1.0], [0.0], [2.0], 1.0)

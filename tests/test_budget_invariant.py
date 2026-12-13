import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from aeration.agents.lease import AgentSide, Grant, Ledger  # noqa: E402


def make_ledger(n=4, p_gen=2.0):
    floors = {f"pond{i}": 0.25 for i in range(n)}
    return Ledger(p_gen, floors)


def test_floors_must_fit():
    try:
        Ledger(0.5, {"a": 0.4, "b": 0.4})
    except ValueError:
        return
    raise AssertionError("expected ValueError")


def test_issue_never_exceeds_budget():
    led = make_ledger(4, p_gen=2.0)
    ok = [led.issue(f"pond{i}", 0, 1.0, 5.0) for i in range(4)]
    assert ok[0] is True
    assert False in ok                     # the budget binds before four grants
    assert led.total_actuated() <= 2.0 + 1e-12
    assert led.rejected >= 1


def test_unacked_reservation_is_held():
    led = make_ledger(2, p_gen=2.0)
    assert led.issue("pond0", 0, 1.0, 5.0)
    # not acknowledged: the reservation still counts, so the second grant
    # that would exceed the budget is refused
    assert not led.issue("pond1", 0, 1.5, 5.0)
    assert led.reserved() <= 2.0 + 1e-12


def test_ack_then_reuse():
    led = make_ledger(2, p_gen=2.0)
    assert led.issue("pond0", 0, 1.0, 5.0)
    assert led.acknowledge("pond0", led.grants["pond0"].gid)
    assert led.issue("pond1", 0, 0.75, 5.0)


def test_agent_rejects_stale_epoch_and_old_gid():
    a = AgentSide("p", 0.25, 2.0)
    assert a.on_grant(5, 1.5, 10)
    assert not a.on_grant(4, 2.0, 11)     # stale epoch
    assert not a.on_grant(5, 2.0, 10)     # duplicate gid
    assert a.power == 1.5


def test_lease_expiry_returns_to_floor():
    a = AgentSide("p", 0.3, 2.0)
    a.on_grant(1, 1.8, 1)
    a.on_lease_expiry()
    assert a.power == 0.3


def test_agent_caps_at_installed_capacity():
    a = AgentSide("p", 0.2, 1.0)
    a.on_grant(1, 9.0, 1)
    assert a.power == 1.0


# ---------------------------------------------------------------------------
# Property-based check of Proposition 1 (v6, fix A6).
#
# An example-based test can only show that one schedule is safe. The test
# below generates random schedules of issue / renew / loss / duplicate /
# delay / crash / partition events, replays them through the grant handler
# with a virtual clock, and asserts the invariant at every tick:
#
#     (P1) sum_i a_i(t) <= P_gen
#     (P2) a_i(t) <= max{g_i, s_i} <= p_i^max
#
# The same generator is run against a no-guard build.  That run is EXPECTED
# to violate (P1): the test passes only if the ablation is caught, so a
# suite in which the no-guard build is also safe is treated as a broken
# test, not as evidence that the guard is unnecessary.
# ---------------------------------------------------------------------------

import random  # noqa: E402


def _random_ledger(rng, n_ponds, p_gen, ttl):
    floors = {f"pond{i}": rng.uniform(0.0, 0.15) for i in range(n_ponds)}
    while sum(floors.values()) >= p_gen:                  # keep A1 feasible
        i = rng.randrange(n_ponds)
        floors[f"pond{i}"] *= 0.5
    led = Ledger(p_gen, floors)
    agents = {
        p: AgentSide(p, s, rng.uniform(0.5, 2.0)) for p, s in floors.items()
    }
    return led, agents, floors


def _replay(rng, guarded, n_ponds=5, p_gen=2.0, ttl=5.0, ticks=60):
    """One random night; returns the list of (tick, total, cap) violations."""
    led, agents, floors = _random_ledger(rng, n_ponds, p_gen, ttl)
    live = set(floors)
    violations = []
    for tick in range(ticks):
        event = rng.choices(
            ["issue", "renew", "loss", "dup", "delay", "crash", "partition"],
            weights=[40, 20, 12, 10, 8, 6, 4],
        )[0]
        pond = rng.choice(sorted(live)) if live else None
        if event == "issue" and pond is not None:
            power = rng.uniform(0.0, 1.5)
            if guarded:
                ok = led.issue(pond, tick, power, ttl)
            else:                                          # no-guard ablation
                led.gid += 1
                led.grants[pond] = Grant(
                    pond, tick, max(power, floors[pond]), ttl, floors[pond], led.gid
                )
                ok = True
            if ok:
                agents[pond].on_grant(tick, led.grants[pond].power, led.grants[pond].gid)
        elif event in ("renew", "dup") and pond is not None:
            g = led.grants.get(pond)
            if g is not None:
                agents[pond].on_grant(g.epoch, g.power, g.gid)   # idempotent
        elif event == "loss" and pond is not None:
            g = led.grants.get(pond)
            if g is not None:
                agents[pond].on_lease_expiry()
        elif event == "delay" and pond is not None:
            g = led.grants.get(pond)
            if g is not None and rng.random() < 0.5:
                agents[pond].on_grant(g.epoch - 1, g.power, g.gid)  # stale epoch
        elif event == "crash" and pond is not None:
            agents[pond].on_lease_expiry()
            live.discard(pond)
            if rng.random() < 0.5:
                live.add(pond)                              # watchdog restart
        elif event == "partition":
            for p in list(live):
                if rng.random() < 0.4:
                    agents[p].on_lease_expiry()

        total = sum(a.power for a in agents.values())
        if total > p_gen + 1e-9:
            violations.append((tick, total, p_gen))
        for p, a in agents.items():
            cap = led.grants[p].power if p in led.grants else floors[p]
            assert a.power <= max(cap, floors[p]) + 1e-9, (event, p, a.power, cap)
            assert a.power <= a.p_max + 1e-9
    return violations


def test_budget_invariant_holds_on_random_schedules():
    for seed in range(200):
        rng = random.Random(seed)
        v = _replay(rng, guarded=True)
        assert not v, f"violation under seed {seed}: {v[:3]}"


def test_agent_never_exceeds_issue_or_floor():
    # P2 is asserted inside _replay; this test makes the property explicit
    # for a small deterministic schedule with a partition in the middle.
    rng = random.Random(12345)
    assert not _replay(rng, guarded=True, n_ponds=8, p_gen=3.0, ticks=120)


def test_no_guard_ablation_is_caught():
    caught = 0
    for seed in range(200):
        rng = random.Random(seed)
        if _replay(rng, guarded=False):
            caught += 1
    assert caught > 0, (
        "the no-guard build never violated the budget: the generator is not "
        "exercising the invariant, so the guarded results above are vacuous"
    )


def test_owner_is_the_conservative_side_of_the_lease():
    from aeration.agents.lease import owner_horizon, pond_expiry, T_RENEW_FRACTION

    for ttl in (1.0, 3.0, 5.0):
        assert owner_horizon(ttl) > pond_expiry(ttl) + 0.1
        assert T_RENEW_FRACTION * ttl <= ttl / 2 + 1e-12


def test_renewal_is_idempotent():
    led = make_ledger(2, p_gen=2.0)
    assert led.issue("pond0", 0, 1.0, 5.0)
    gid = led.grants["pond0"].gid
    before = led.reserved()
    assert led.renew("pond0", gid)
    assert led.renew("pond0", gid)
    assert led.reserved() == before
    assert not led.renew("pond0", gid + 99)

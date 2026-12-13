"""Grant-and-lease protocol and the budget invariant (Proposition 1)."""

from dataclasses import dataclass, field
from typing import Dict

# Two-clock assumptions of Proposition 1 (A5).  A pond starts its timer when
# the grant arrives, so its lease ends no later than TTL*(1-eps_c); the owner,
# which cannot observe arrival times, releases the reservation only after
# TTL*(1+eps_c) + d_max and is therefore the conservative side.
EPS_C = 1e-4          # relative oscillator drift (100 ppm)
D_MAX = 0.5           # bound on one-way delay, seconds
T_RENEW_FRACTION = 0.5  # T_renew <= TTL/2


def pond_expiry(ttl: float, eps_c: float = EPS_C) -> float:
    return ttl * (1.0 - eps_c)


def owner_horizon(ttl: float, eps_c: float = EPS_C, d_max: float = D_MAX) -> float:
    return ttl * (1.0 + eps_c) + d_max


@dataclass
class Grant:
    pond: str
    epoch: int
    power: float
    ttl: float
    floor: float
    gid: int
    acked: bool = False
    expired: bool = False


@dataclass
class Ledger:
    """Owner-side reservations.

    The reservation of a pond is the largest of its new grant and any grant
    that is still unexpired or unacknowledged, because the pond may still be
    drawing the old value.
    """

    p_gen: float
    floors: Dict[str, float]
    grants: Dict[str, Grant] = field(default_factory=dict)
    gid: int = 0
    rejected: int = 0

    def __post_init__(self):
        if sum(self.floors.values()) > self.p_gen + 1e-12:
            raise ValueError("floors exceed the generator rating")

    def reserved(self) -> float:
        total = 0.0
        for pond, floor in self.floors.items():
            g = self.grants.get(pond)
            total += floor if g is None else max(floor, g.power)
        return total

    def issue(self, pond: str, epoch: int, power: float, ttl: float) -> bool:
        """Issue a grant only if the sum of reservations stays within p_gen."""
        self.gid += 1
        floor = self.floors[pond]
        proposal = Grant(pond, epoch, max(power, floor), ttl, floor, self.gid)
        previous = self.grants.get(pond)
        self.grants[pond] = proposal
        if self.reserved() > self.p_gen + 1e-12:
            if previous is None:
                del self.grants[pond]
            else:
                self.grants[pond] = previous
            self.rejected += 1
            return False
        return True

    def renew(self, pond: str, gid: int) -> bool:
        """Heartbeat renewal: idempotent, changes neither power nor reservation."""
        g = self.grants.get(pond)
        return g is not None and g.gid == gid

    def acknowledge(self, pond: str, gid: int) -> bool:
        g = self.grants.get(pond)
        if g is None or g.gid != gid:
            return False
        g.acked = True
        return True

    def expire(self, pond: str, gid: int) -> None:
        g = self.grants.get(pond)
        if g is not None and g.gid == gid:
            g.expired = True
            g.power = g.floor

    def actuated(self, pond: str) -> float:
        g = self.grants.get(pond)
        if g is None or g.expired:
            return self.floors[pond]
        return g.power

    def total_actuated(self) -> float:
        return sum(self.actuated(p) for p in self.floors)


class AgentSide:
    """The only component allowed to write the relay."""

    def __init__(self, pond: str, floor: float, p_max: float):
        self.pond, self.floor, self.p_max = pond, floor, p_max
        self.power = floor
        self.epoch = -1
        self.gid = -1

    def on_grant(self, epoch: int, power: float, gid: int, owner_ok: bool = True) -> bool:
        if not owner_ok or epoch < self.epoch or gid <= self.gid:
            return False
        self.epoch, self.gid = epoch, gid
        self.power = min(max(power, self.floor), self.p_max)
        return True

    def on_lease_expiry(self) -> None:
        self.power = self.floor

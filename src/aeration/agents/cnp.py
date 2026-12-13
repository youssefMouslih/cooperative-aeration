"""Contract net regime: greedy award with idempotence and lease accounting."""

from dataclasses import dataclass, field
from typing import Callable, List, Sequence


@dataclass
class Award:
    contractor: str
    epoch: int
    task: int
    quantity: float
    accepted: bool
    acked: bool = False


@dataclass
class CNPResult:
    allocation: dict
    rounds: int
    messages: int
    awards: List[Award] = field(default_factory=list)


class ContractNet:
    """Manager side of V1 (iterative) and V2 (batch) CNP.

    `bid` maps a contractor to (marginal_utility, capacity_left). Awarding the
    largest next increment is optimal for the discretised problem when every
    utility is concave, because the increments of each pond form a
    non-increasing sequence.
    """

    def __init__(self, floors: dict, p_gen: float, delta: float = 0.1,
                 max_rounds: int = 400):
        self.floors = dict(floors)
        self.p_gen = p_gen
        self.delta = delta
        self.max_rounds = max_rounds
        self._seen = set()

    def run(self, bid: Callable[[str, float], tuple]) -> CNPResult:
        alloc = dict(self.floors)
        budget = self.p_gen - sum(self.floors.values())
        if budget < 0:
            raise ValueError("floors exceed the generator rating")
        r, messages, awards = 0, 0, []
        while budget >= self.delta and r < self.max_rounds:
            proposals = {}
            for cid, x in alloc.items():
                b, cap = bid(cid, x)
                messages += 2  # cfp + propose
                if cap > 0 and b > 0:
                    proposals[cid] = (b, cap)
            if not proposals:
                break
            winner = max(proposals, key=lambda c: (proposals[c][0], -int(c[0])
                                                    if c[0].isdigit() else 0))
            q = min(self.delta, proposals[winner][1], budget)
            award = Award(winner, 0, r, q, accepted=True)
            messages += 2  # award + ack
            if (award.epoch, award.task, winner) in self._seen:
                r += 1
                continue
            self._seen.add((award.epoch, award.task, winner))
            alloc[winner] += q
            budget -= q
            award.acked = True
            awards.append(award)
            r += 1
        return CNPResult(allocation=alloc, rounds=r, messages=messages, awards=awards)

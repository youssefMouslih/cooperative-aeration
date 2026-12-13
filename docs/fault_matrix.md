# Fault matrix

| Failure | Detection | Reaction | Budget guarantee |
|---|---|---|---|
| Agent crash | LWT on status; missed request | owner drops it from the live set after lease expiry; local watchdog de-energises the relay | grant reserved until expiry, then released |
| Owner crash | LWT; missing price | next lowest identifier takes over with a new epoch | old grants stay reserved; revoke to floors if the ledger is incomplete |
| Sensor failure or drift | range check, staleness flag | pessimistic estimate, bounded margin | request still passes the guard |
| Message loss | missing request or ack; counter | stale substitution, one retry, fallback at loss_max | unacknowledged grant is not counted |
| Delay | epoch and timestamp | late message discarded; retained value used | late grant fails the epoch test |
| Duplicate | (epoch, gid) | idempotent | reservation unchanged |
| Broker restart | persistent session lost | retained grants and prices reloaded, else floors | floors sum below P_gen |
| Partition | heartbeat timeout on both sides | both sides revert to floors; only the fencing-token holder grants above them | the minority cannot create budget |

Tested by `tests/test_budget_invariant.py`. The example tests cover grants, reservations, staleness,
duplicates and expiry. The property-based tests replay random sequences of issue, renewal, loss,
duplication, delay, crash and partition events with a virtual clock and assert `sum_i a_i(t) <= P_gen`
and `a_i(t) <= max{g_i, s_i}` at every tick; the same generator is run against a no-guard build, which
is expected to violate the invariant, so a run in which the ablation is also safe is reported as a
broken test rather than as a result. Broker-level injection is covered by the campaign harness.

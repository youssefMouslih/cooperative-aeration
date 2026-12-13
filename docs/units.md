# Units

| Quantity | Symbol | Unit |
|---|---|---|
| Power, budget, grant | p_i, P_gen, g_i | kW |
| Energy, fuel | E | kWh |
| Concentration | C_i, DO_i | mg/L |
| Volume, surface | V_i, A_i | m^3, m^2 |
| Density, biomass | B_i | kg/m^3, kg |
| Reaeration, respiration | k_i, rho_i | 1/h, mg/L/h |
| Oxygen transfer | eta_i | g/kWh |
| Species value | nu_i | currency/kg |
| Deficit penalty | kappa | currency/(mg/L)^2 |
| Fuel cost | c | currency/kWh |
| Time, step, horizon | t, T_s, H | h, min, h |
| Price | lambda | currency/kWh |
| Utility, loss | U_i, L | currency |
| Weights, indices | w_i, J | – |

## Checks performed by the code

* `c*H` is a currency per kW (test: `tests/test_guard.py`).
* `dt*k <= 1` (concavity of the prediction; `is_concave`).
* `sum(s_i) <= P_gen` (Proposition 1; `Ledger.__post_init__`).
* `TTL < T_s` (lease before the next decision; configuration loader).
* theta_max <= 20 kW gives 15 bisection iterations at 1e-3 kW.

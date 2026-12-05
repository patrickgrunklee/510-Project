# Base-case SPC and scrap reduction summary

SPC (Statistical Process Control) is implemented in both cells for a total cost of **$24,000**. Our base case assumes a **75% relative reduction in each station/model scrap probability**, leaving 25% of the original rate. For example, a 4% scrap rate becomes 1%. Lower scrap allowances mean fewer input kits are required for the same planned finished output.

## Assumptions

| Item | Base-case assumption |
| --- | --- |
| Cells covered | Fabrication (1–8) and Assembly (9–12) |
| Models covered | M860, M970, M1080 |
| Relative scrap reduction | 75% |
| Calculation | After SPC = original scrap probability × 0.25 |
| Original zero scrap probabilities | Remain zero |
| Simulation setting | `scrap_on=True`, `scrap_scale=0.25` |
| Project allowance | SPC reduces scrap by 50–75%; our base case uses 75% |

The tables show per-part scrap probabilities at each station. The drop is measured in percentage points (pp). These rates should not be added to calculate a finished-product scrap rate because the models include branching and assembly. Actual simulated scrap counts also depend on throughput and random outcomes.

## Implementation cost

| Cell | Workstations | Cost per cell | SPC cost |
| --- | --- | ---: | ---: |
| Fabrication | 1–8 | $12,000 | $12,000 |
| Assembly | 9–12 | $12,000 | $12,000 |
| **Total** | **12 stations across 2 cells** | | **$24,000** |

SPC is charged per cell, covering all three models; the cost is not multiplied by workstation or model count. This table covers SPC only. The project does not specify a separate annual SPC charge.

## M860

| Station | Before SPC | After SPC | Drop (pp) | Relative reduction |
| --- | ---: | ---: | ---: | --- |
| 1-M | 0% | 0% | 0 | N/A — already zero |
| 2-M | 1% | 0.25% | 0.75 | 75% |
| 3-A | 2% | 0.5% | 1.5 | 75% |
| 4-A | 3% | 0.75% | 2.25 | 75% |
| 5-A | 5% | 1.25% | 3.75 | 75% |
| 6-A | 1% | 0.25% | 0.75 | 75% |
| 7-M | 3% | 0.75% | 2.25 | 75% |
| 8-A | 4% | 1% | 3 | 75% |
| 9-M | 4% | 1% | 3 | 75% |
| 10-M | 2% | 0.5% | 1.5 | 75% |
| 11-A | 3% | 0.75% | 2.25 | 75% |
| 12-M | 0% | 0% | 0 | N/A — already zero |

## M970

| Station | Before SPC | After SPC | Drop (pp) | Relative reduction |
| --- | ---: | ---: | ---: | --- |
| 1-M | 0% | 0% | 0 | N/A — already zero |
| 2-M | 0.5% | 0.125% | 0.375 | 75% |
| 3-A | 1.5% | 0.375% | 1.125 | 75% |
| 4-A | 2% | 0.5% | 1.5 | 75% |
| 5-A | 4% | 1% | 3 | 75% |
| 6-A | 1% | 0.25% | 0.75 | 75% |
| 7-M | 0% | 0% | 0 | N/A — station not visited |
| 8-A | 3% | 0.75% | 2.25 | 75% |
| 9-M | 2.8% | 0.7% | 2.1 | 75% |
| 10-M | 1.5% | 0.375% | 1.125 | 75% |
| 11-A | 2.4% | 0.6% | 1.8 | 75% |
| 12-M | 0% | 0% | 0 | N/A — already zero |

## M1080

| Station | Before SPC | After SPC | Drop (pp) | Relative reduction |
| --- | ---: | ---: | ---: | --- |
| 1-M | 0% | 0% | 0 | N/A — already zero |
| 2-M | 0.5% | 0.125% | 0.375 | 75% |
| 3-A | 1.3% | 0.325% | 0.975 | 75% |
| 4-A | 2.2% | 0.55% | 1.65 | 75% |
| 5-A | 6% | 1.5% | 4.5 | 75% |
| 6-A | 1% | 0.25% | 0.75 | 75% |
| 7-M | 0% | 0% | 0 | N/A — station not visited |
| 8-A | 3% | 0.75% | 2.25 | 75% |
| 9-M | 3% | 0.75% | 2.25 | 75% |
| 10-M | 1.6% | 0.4% | 1.2 | 75% |
| 11-A | 2.3% | 0.575% | 1.725 | 75% |
| 12-M | 0% | 0% | 0 | N/A — already zero |

## Sources

| Source | Purpose |
| --- | --- |
| [Project description — Additional Data](../../project-description_2026_fall.doc) | $12,000 per cell; 50–75% scrap reduction |
| [Simulation parameters](../lcd_sim/params.py) | Original station/model scrap probabilities and scaling calculation |
| [Phase 2 assumptions notebook](../phase2_assumptions_simulation.ipynb) | SPC in both cells using `scrap_scale=0.25` |
| [Heijunka notebook](../heijunka_simulation.ipynb) | Uses the same SPC assumption |

The shared scenario class defaults to `scrap_scale=1.0` (original scrap rates); the SPC notebooks explicitly select `0.25` for the base case summarized here.

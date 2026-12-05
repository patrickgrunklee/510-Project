# Base-case setup time reduction summary

All times are in minutes per setup, before the station-efficiency adjustment. “Before” is the original setup input, reconstructed as four times the current input; “after” is the current base-case input in `../lcd_sim/params.py`.

| Assumption | Base case |
| --- | --- |
| Reduction | 75% of original setup time |
| Time remaining | 25% of original setup time |
| Coverage | Every workstation, for all three models where setup time is nonzero |
| Original zero setup times | Remain zero |
| Stations previously reduced: 3-A, 4-A, 5-A, 8-A, 11-A | Reduction applied once; no additional 75% cut |
| No-setup trials | Excluded; those trials set setup time to zero |
| Effective simulated setup duration | After-reduction input ÷ station efficiency |

## Implementation cost

The base-case 75% setup reduction uses the project's **61–75% cost tier: $17,000 per workstation**. Across all 12 workstations in the two cells, the total implementation cost is **$204,000**.

| Cell | Workstations | Number of workstations | Cost per workstation | Total cost |
| --- | --- | ---: | ---: | ---: |
| Fabrication | 1-M through 8-A | 8 | $17,000 | $136,000 |
| Assembly | 9-M through 12-M | 4 | $17,000 | $68,000 |
| **Total** | **All 12 workstations across 2 cells** | **12** | | **$204,000** |

The cost is counted once per workstation, covering all three models and the parallel machines assigned to that workstation. It is not multiplied by model count or cell count again. Every workstation has a nonzero setup time for at least one model. This summary treats the setup-reduction cost as a one-time implementation expense; the project does not specify a separate annual setup-reduction charge. SPC costs are listed separately in the [SPC and scrap reduction summary](spc_scrap_reduction_summary.md).

| Setup reduction tier | Project cost per workstation |
| --- | ---: |
| 0–30% | $1,500 |
| 31–50% | $5,000 |
| 51–60% | $9,500 |
| **61–75% — base case** | **$17,000** |

## M860

| Station | Before (min) | After (min) | Time saved (min) | Reduction |
| --- | ---: | ---: | ---: | --- |
| 1-M | 15 | 3.75 | 11.25 | 75% |
| 2-M | 20 | 5 | 15 | 75% |
| 3-A | 5 | 1.25 | 3.75 | 75% |
| 4-A | 8 | 2 | 6 | 75% |
| 5-A | 15 | 3.75 | 11.25 | 75% |
| 6-A | 10 | 2.5 | 7.5 | 75% |
| 7-M | 12 | 3 | 9 | 75% |
| 8-A | 10 | 2.5 | 7.5 | 75% |
| 9-M | 5 | 1.25 | 3.75 | 75% |
| 10-M | 5 | 1.25 | 3.75 | 75% |
| 11-A | 10 | 2.5 | 7.5 | 75% |
| 12-M | 5 | 1.25 | 3.75 | 75% |

## M970

| Station | Before (min) | After (min) | Time saved (min) | Reduction |
| --- | ---: | ---: | ---: | --- |
| 1-M | 0 | 0 | 0 | N/A — already zero |
| 2-M | 0 | 0 | 0 | N/A — already zero |
| 3-A | 10 | 2.5 | 7.5 | 75% |
| 4-A | 10 | 2.5 | 7.5 | 75% |
| 5-A | 60 | 15 | 45 | 75% |
| 6-A | 0 | 0 | 0 | N/A — already zero |
| 7-M | 0 | 0 | 0 | N/A — station not visited |
| 8-A | 10 | 2.5 | 7.5 | 75% |
| 9-M | 0 | 0 | 0 | N/A — already zero |
| 10-M | 0 | 0 | 0 | N/A — already zero |
| 11-A | 10 | 2.5 | 7.5 | 75% |
| 12-M | 0 | 0 | 0 | N/A — already zero |

## M1080

| Station | Before (min) | After (min) | Time saved (min) | Reduction |
| --- | ---: | ---: | ---: | --- |
| 1-M | 0 | 0 | 0 | N/A — already zero |
| 2-M | 0 | 0 | 0 | N/A — already zero |
| 3-A | 12 | 3 | 9 | 75% |
| 4-A | 14 | 3.5 | 10.5 | 75% |
| 5-A | 65 | 16.25 | 48.75 | 75% |
| 6-A | 0 | 0 | 0 | N/A — already zero |
| 7-M | 0 | 0 | 0 | N/A — station not visited |
| 8-A | 15 | 3.75 | 11.25 | 75% |
| 9-M | 0 | 0 | 0 | N/A — already zero |
| 10-M | 0 | 0 | 0 | N/A — already zero |
| 11-A | 15 | 3.75 | 11.25 | 75% |
| 12-M | 0 | 0 | 0 | N/A — already zero |

## Sources

| Source | Purpose |
| --- | --- |
| [Project description — Additional Data](../../project-description_2026_fall.doc) | Setup-reduction cost tiers, charged per workstation |
| [Simulation README](../README.md#modeling-assumptions-to-confirm) | Documents the station-wide 75% reduction and no double reduction |
| [Routing inputs and effective-time calculation](../lcd_sim/params.py) | Current setup inputs for all models and station-efficiency adjustment |
| [Phase 2 assumptions](../phase2_assumptions.md) | States the 75% reduction across all workstations |

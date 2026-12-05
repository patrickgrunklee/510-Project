# Machine counts and utilization summary

The plan grows from **23 machines/benches in Year 1** to **28 in Year 2** and **34 in Year 3**, across Fabrication and Assembly. Manual stations (M) are benches; automatic stations (A) are machines. Parallel resources at a station serve all three models; counts are not multiplied by model count.

## Machine counts by year

| Station | Cell | Year 1 | Year 2 | Year 3 |
| --- | --- | ---: | ---: | ---: |
| 1-M | Fabrication | 2 | 2 | 2 |
| 2-M | Fabrication | 1 | 2 | 2 |
| 3-A | Fabrication | 1 | 1 | 2 |
| 4-A | Fabrication | 1 | 1 | 1 |
| 5-A | Fabrication | 4 | 5 | 6 |
| 6-A | Fabrication | 2 | 2 | 3 |
| 7-M | Fabrication | 1 | 1 | 1 |
| 8-A | Fabrication | 2 | 2 | 2 |
| 9-M | Assembly | 4 | 5 | 6 |
| 10-M | Assembly | 3 | 4 | 5 |
| 11-A | Assembly | 1 | 2 | 2 |
| 12-M | Assembly | 1 | 1 | 2 |

| Cell | Year 1 total | Year 2 total | Year 3 total |
| --- | ---: | ---: | ---: |
| Fabrication | 14 | 16 | 19 |
| Assembly | 9 | 12 | 15 |
| **Plant total** | 23 | 28 | 34 |

## Year 3 simulated utilization

These are the **saved single-replication results** from the station utilization table in `heijunka_simulation.ipynb`: Year 3, heijunka releases, workcell setups, and SPC (`scrap_scale=0.25`). They cover an 8-week measurement after a 2-week warm-up, using seed 1. Setup inputs retain 25% of original times. Breakdowns and planned maintenance remain enabled. The simulation was not rerun for this summary.

Utilization = (processing time + setup time) ÷ scheduled productive time, averaged across parallel machines at each station. Operator waiting, downtime, and idle time are excluded from the numerator. Values below are converted from the notebook’s saved fractions, rounded to three decimals.

| Station | Cell | Machines/benches | Simulated utilization |
| --- | --- | ---: | ---: |
| 1-M | Fabrication | 2 | 83.0% |
| 2-M | Fabrication | 2 | 60.8% |
| 3-A | Fabrication | 2 | 50.8% |
| 4-A | Fabrication | 1 | 60.8% |
| 5-A | Fabrication | 6 | 76.8% |
| 6-A | Fabrication | 3 | 60.0% |
| 7-M | Fabrication | 1 | 39.1% |
| 8-A | Fabrication | 2 | 68.9% |
| 9-M | Assembly | 6 | 86.8% |
| 10-M | Assembly | 5 | 85.2% |
| 11-A | Assembly | 2 | 68.3% |
| 12-M | Assembly | 2 | 57.6% |

The highest utilization in this saved run is at **9-M (86.8%)**, followed by **10-M (85.2%)** and **1-M (83.0%)**. These values describe this run, rather than averages across ten replications.

## Historical planning utilization — Years 1–3

These are the Phase 1 rough-cut planning estimates stored as `PHASE1_UTIL`. They are reference figures and do not represent the simulated SPC results above.

| Station | Year 1 planning utilization | Year 2 planning utilization | Year 3 planning utilization |
| --- | ---: | ---: | ---: |
| 1-M | 66.11% | 79.54% | 95.97% |
| 2-M | 96.78% | 58.28% | 70.38% |
| 3-A | 78.72% | 95.98% | 58.67% |
| 4-A | 49.29% | 58.47% | 69.54% |
| 5-A | 87.27% | 84.95% | 86.36% |
| 6-A | 66.87% | 81.69% | 66.71% |
| 7-M | 34.16% | 38.86% | 44.22% |
| 8-A | 51.39% | 62.05% | 75.13% |
| 9-M | 92.39% | 90.03% | 91.62% |
| 10-M | 99.18% | 90.24% | 87.80% |
| 11-A | 96.84% | 58.03% | 69.73% |
| 12-M | 79.86% | 95.78% | 57.59% |

## Sources

| Source | Purpose |
| --- | --- |
| [Simulation parameters](../lcd_sim/params.py) | `MACHINES` and `PHASE1_UTIL`, Years 1–3 |
| [Heijunka simulation notebook](../heijunka_simulation.ipynb) | Saved Year 3 station utilization results and scenario settings |
| [Statistics calculations](../lcd_sim/stats.py) | Machine utilization formula and station averaging |

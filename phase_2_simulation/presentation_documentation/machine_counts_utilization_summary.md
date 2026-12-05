# Machine counts and utilization summary

The plan grows from **23 machines/benches in Year 1** to **28 in Year 2** and **34 in Year 3**, across Fabrication and Assembly. Installed equipment value grows from **$137,200** to **$170,400** to **$206,600**. Manual stations (M) are benches; automatic stations (A) are machines. Parallel resources at a station serve all three models; counts are not multiplied by model count.

Both tested machine reductions were rejected in favor of shorter queues and flow time. The current plan retains **two at 8-A in Year 1** and **three at 6-A in Year 3**. SPC and setup-reduction assumptions remain unchanged. The [8-A](8a_machine_reduction_validation.md) and [6-A](6a_machine_reduction_validation.md) comparisons document the alternatives.

## Current simulation — machine counts and utilization, Years 1–3

Each year was run with its current planned machines, operators, demand, EOQ, and learning factor. All three runs use heijunka releases, staggered workcell setups, a 75% setup-time reduction, and SPC (`scrap_scale=0.25`). Breakdowns and planned maintenance are enabled; TQM is off. Each value is from one replication (seed 1), with 2 weeks of warm-up followed by 8 measurement weeks. These are simulated results, not the historical planning estimates.

| Station | Year 1 machines | Year 1 utilization | Year 2 machines | Year 2 utilization | Year 3 machines | Year 3 utilization |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1-M | 2 | 57.33% | 2 | 69.11% | 2 | 82.96% |
| 2-M | 1 | 83.72% | 2 | 50.59% | 2 | 60.81% |
| 3-A | 1 | 68.04% | 1 | 83.13% | 2 | 50.83% |
| 4-A | 1 | 42.71% | 1 | 50.99% | 1 | 60.76% |
| 5-A | 4 | 77.27% | 5 | 75.49% | 6 | 76.85% |
| 6-A | 2 | 60.32% | 2 | 73.64% | 3 | 59.98% |
| 7-M | 1 | 29.97% | 1 | 34.51% | 1 | 39.12% |
| 8-A | 2 | 47.08% | 2 | 57.00% | 2 | 68.89% |
| 9-M | 4 | 88.11% | 5 | 85.77% | 6 | 86.79% |
| 10-M | 3 | 96.83% | 4 | 88.01% | 5 | 85.19% |
| 11-A | 1 | 94.51% | 2 | 57.00% | 2 | 68.31% |
| 12-M | 1 | 80.35% | 1 | 96.31% | 2 | 57.62% |
| **Total machines** | **23** | — | **28** | — | **34** | — |

Utilization includes processing and setup, averaged across the parallel machines at each station. The denominator is scheduled productive time; operator waiting, breakdowns, maintenance, and idle time do not count as utilization. All years retain the original machine counts. These runs do not establish a minimum-machine configuration.

[Detailed run results and accounting checks](machine_utilization_simulation_results.json).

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

## Machine costs by year

Equipment cost is the project purchase price per machine or bench times the number installed. The table shows the total installed equipment value each year and the new purchases needed to move from one year to the next. These figures cover equipment purchases only. They exclude labor, floor space, training, annual operating costs, setup reduction ($204,000) and SPC ($24,000).

| Station | Cell | Unit cost | Year 1 value | Year 2 value | Year 3 value | Added in Year 2 | Added in Year 3 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1-M | Fabrication | $800 | $1,600 | $1,600 | $1,600 | — | — |
| 2-M | Fabrication | $1,000 | $1,000 | $2,000 | $2,000 | $1,000 | — |
| 3-A | Fabrication | $9,000 | $9,000 | $9,000 | $18,000 | — | $9,000 |
| 4-A | Fabrication | $12,000 | $12,000 | $12,000 | $12,000 | — | — |
| 5-A | Fabrication | $15,000 | $60,000 | $75,000 | $90,000 | $15,000 | $15,000 |
| 6-A | Fabrication | $8,000 | $16,000 | $16,000 | $24,000 | — | $8,000 |
| 7-M | Fabrication | $800 | $800 | $800 | $800 | — | — |
| 8-A | Fabrication | $5,600 | $11,200 | $11,200 | $11,200 | — | — |
| 9-M | Assembly | $1,500 | $6,000 | $7,500 | $9,000 | $1,500 | $1,500 |
| 10-M | Assembly | $1,200 | $3,600 | $4,800 | $6,000 | $1,200 | $1,200 |
| 11-A | Assembly | $14,500 | $14,500 | $29,000 | $29,000 | $14,500 | — |
| 12-M | Assembly | $1,500 | $1,500 | $1,500 | $3,000 | — | $1,500 |
| **Plant total** | | | **$137,200** | **$170,400** | **$206,600** | **$33,200** | **$36,200** |

| Cell | Year 1 value | Year 2 value | Year 3 value |
| --- | ---: | ---: | ---: |
| Fabrication | $111,600 | $127,600 | $159,600 |
| Assembly | $25,600 | $42,800 | $47,000 |
| **Plant total** | **$137,200** | **$170,400** | **$206,600** |

Cumulative equipment purchases over the three years are **$206,600**: $137,200 to start up in Year 1, $33,200 added in Year 2, and $36,200 added in Year 3. Machines bought in earlier years stay in service, so later years only add to them. The two rejected reductions would have saved $5,600 (one 8-A in Year 1) and $8,000 (one 6-A in Year 3).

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
| [Simulation parameters](../lcd_sim/params.py) | Current `MACHINES`, equipment unit costs (`STATION_INFO`), and historical `PHASE1_UTIL` |
| [8-A reduction validation](8a_machine_reduction_validation.md) | Rejected Year 1 machine reduction |
| [6-A reduction validation](6a_machine_reduction_validation.md) | Rejected Year 3 machine reduction |
| [Heijunka simulation notebook](../heijunka_simulation.ipynb) | Heijunka and SPC scenario settings |
| [Statistics calculations](../lcd_sim/stats.py) | Machine utilization formula and station averaging |

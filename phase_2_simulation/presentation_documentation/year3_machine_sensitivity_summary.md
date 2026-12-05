# Year 3 small machine sensitivity scan

**Scope:** 23 configurations: the current 34-machine plan, then one fewer and one extra machine at each station where at least one machine remains. Only one station changes at a time. The adopted plan is unchanged.

## Settings

| Item | Setting |
| --- | --- |
| Replications | 5 per configuration; seeds 1–5 (115 runs total) |
| Measurement | 8 weeks after 2 warm-up weeks |
| Year / releases | Year 3; heijunka, fixed arrival rate and planned mix |
| Staffing | 7 Fabrication and 13 Assembly operators per shift; unchanged |
| Improvements | SPC: 75% lower scrap probabilities; setup times reduced by 75% |
| Setup / maintenance | Staggered workcell setups; breakdowns and PM enabled; TQM off |
| Cost | Equipment purchase value only; excludes labor, floor space, training, and annual operating costs |

Results are a screening pass, not a validated annual production plan. All configurations use the same seeds, but changed event order changes the random draws attached to individual parts. No 90% utilization rule is imposed. Actual simulated utilization cannot exceed 100%; insufficient capacity appears as lost output and/or growing WIP.

## Cost, flow time, and WIP

![Equipment cost versus flow time and WIP](../outputs/photos/year3_machine_sensitivity.png)

Each point is a configuration mean. Color shows the lowest model-level mean output as a percentage of demand. Check output before interpreting a cheap or fast point as an improvement: lower output can make completed-part flow time misleading. This is a sensitivity plot, not a certified feasible Pareto frontier; an output/service target and longer validation are still needed.

## All configurations

| Configuration | Machines | Equipment cost | Cost change | Total output / demand | Lowest model mean / demand | Avg flow (min) | P90 (min) | Avg WIP | Ending WIP |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Baseline | 34 | $206,600 | $0 | 100.06% | 99.96% | 34.02 | 50.57 | 42.57 | 55.20 |
| -1 at 1-M | 33 | $205,800 | -$800 | 60.43% | 60.35% | 10737.33 | 16449.70 | 9078.96 | 15114.60 |
| +1 at 1-M | 35 | $207,400 | +$800 | 100.07% | 99.96% | 33.75 | 49.74 | 42.38 | 54.00 |
| -1 at 2-M | 33 | $205,600 | -$1,000 | 82.20% | 82.01% | 5216.14 | 7961.38 | 8535.19 | 14187.40 |
| +1 at 2-M | 35 | $207,600 | +$1,000 | 100.02% | 99.79% | 33.42 | 49.10 | 42.17 | 52.40 |
| -1 at 3-A | 33 | $197,600 | -$9,000 | 95.50% | 95.41% | 1319.00 | 2011.19 | 3248.74 | 5377.80 |
| +1 at 3-A | 35 | $215,600 | +$9,000 | 100.00% | 99.85% | 33.66 | 49.11 | 42.02 | 55.20 |
| +1 at 4-A | 35 | $218,600 | +$12,000 | 100.07% | 99.91% | 33.23 | 47.05 | 41.41 | 39.20 |
| -1 at 5-A | 33 | $191,600 | -$15,000 | 100.04% | 99.99% | 37.65 | 63.33 | 53.98 | 56.40 |
| +1 at 5-A | 35 | $221,600 | +$15,000 | 100.10% | 99.90% | 33.28 | 48.10 | 40.91 | 51.40 |
| -1 at 6-A | 33 | $198,600 | -$8,000 | 100.01% | 99.79% | 36.86 | 61.87 | 51.16 | 56.00 |
| +1 at 6-A | 35 | $214,600 | +$8,000 | 100.05% | 99.99% | 33.27 | 47.96 | 41.37 | 45.80 |
| +1 at 7-M | 35 | $207,400 | +$800 | 100.04% | 99.94% | 33.32 | 48.81 | 41.72 | 55.00 |
| -1 at 8-A | 33 | $201,000 | -$5,600 | 70.16% | 69.97% | 8097.53 | 12405.64 | 6700.93 | 11130.20 |
| +1 at 8-A | 35 | $212,200 | +$5,600 | 100.03% | 99.93% | 32.37 | 46.18 | 41.30 | 50.80 |
| -1 at 9-M | 33 | $205,100 | -$1,500 | 96.11% | 96.03% | 1147.99 | 1723.15 | 955.24 | 1539.80 |
| +1 at 9-M | 35 | $208,100 | +$1,500 | 100.01% | 99.72% | 34.96 | 54.34 | 43.61 | 67.60 |
| -1 at 10-M | 33 | $205,400 | -$1,200 | 94.03% | 93.83% | 1701.23 | 2576.21 | 1397.38 | 2281.80 |
| +1 at 10-M | 35 | $207,800 | +$1,200 | 99.96% | 99.84% | 33.54 | 49.20 | 42.06 | 56.60 |
| -1 at 11-A | 33 | $192,100 | -$14,500 | 73.36% | 73.22% | 7230.91 | 11097.17 | 5863.99 | 9753.20 |
| +1 at 11-A | 35 | $221,100 | +$14,500 | 99.94% | 99.59% | 33.39 | 48.60 | 42.11 | 57.80 |
| -1 at 12-M | 33 | $205,100 | -$1,500 | 86.89% | 86.80% | 3596.21 | 5504.10 | 2905.98 | 4811.80 |
| +1 at 12-M | 35 | $208,100 | +$1,500 | 100.08% | 99.90% | 33.53 | 49.13 | 41.93 | 57.00 |

All entries except machine count and equipment cost are averages across five replications. P90 is the average of each run’s P90. Ending WIP is a point-in-time measure; a large increase compared with baseline is a warning, not by itself a measured growth rate.

## Output by model and affected-station utilization

| Configuration | M860 output / demand | M970 output / demand | M1080 output / demand | Worst model/run output / demand | Affected station utilization |
| --- | ---: | ---: | ---: | ---: | ---: |
| Baseline | 100.08% | 100.14% | 99.96% | 99.72% | — |
| -1 at 1-M | 60.46% | 60.50% | 60.35% | 60.09% | 99.99% |
| +1 at 1-M | 100.13% | 100.14% | 99.96% | 99.64% | 55.35% |
| -1 at 2-M | 82.25% | 82.37% | 82.01% | 81.76% | 99.57% |
| +1 at 2-M | 100.26% | 100.01% | 99.79% | 99.64% | 40.60% |
| -1 at 3-A | 95.64% | 95.45% | 95.41% | 95.18% | 96.57% |
| +1 at 3-A | 100.08% | 100.07% | 99.85% | 99.55% | 33.95% |
| +1 at 4-A | 100.26% | 100.03% | 99.91% | 99.79% | 30.49% |
| -1 at 5-A | 100.13% | 99.99% | 99.99% | 99.82% | 91.88% |
| +1 at 5-A | 100.30% | 100.08% | 99.90% | 99.58% | 66.04% |
| -1 at 6-A | 100.08% | 100.17% | 99.79% | 99.46% | 89.89% |
| +1 at 6-A | 100.10% | 100.04% | 99.99% | 99.75% | 45.03% |
| +1 at 7-M | 100.16% | 100.02% | 99.94% | 99.68% | 19.59% |
| -1 at 8-A | 70.26% | 70.25% | 69.97% | 69.71% | 96.35% |
| +1 at 8-A | 100.10% | 100.06% | 99.93% | 99.83% | 46.03% |
| -1 at 9-M | 96.16% | 96.13% | 96.03% | 95.81% | 100.00% |
| +1 at 9-M | 100.19% | 100.14% | 99.72% | 99.26% | 74.39% |
| -1 at 10-M | 94.12% | 94.15% | 93.83% | 93.34% | 100.00% |
| +1 at 10-M | 99.94% | 100.12% | 99.84% | 99.54% | 70.92% |
| -1 at 11-A | 73.40% | 73.46% | 73.22% | 73.07% | 99.72% |
| +1 at 11-A | 100.14% | 100.09% | 99.59% | 99.50% | 45.54% |
| -1 at 12-M | 86.93% | 86.94% | 86.80% | 86.61% | 99.96% |
| +1 at 12-M | 100.14% | 100.19% | 99.90% | 99.73% | 38.40% |

The detailed summary JSON includes utilization at all twelve stations for every configuration.

## Screening findings

- Removing one machine at 5-A saves $15,000, with mean flow time increasing from 34.02 to 37.65 minutes and average WIP from 42.57 to 53.98 parts. This is the main new cost-saving candidate for further validation, not an adopted change.
- Removing one at 6-A saves $8,000, with mean flow time of 36.86 minutes and WIP of 51.16 parts. This reproduces the previously examined tradeoff; the decision to retain the third machine remains in place.
- The other eight removal cases show output losses and very large WIP/flow-time increases. High simulated utilization does not capture the unmet workload in those cases.
- Adding one at 8-A has the largest observed short-run flow-time reduction: 34.02 to 32.37 minutes (about 4.8%), for $5,600. This is a candidate for longer validation, not a confirmed economic benefit.
- Other individual additions give small flow-time changes. The 9-M addition worsens mean flow time in this scan, consistent with the earlier full-year experiment.
- These 8-week values differ from earlier 50-week averages. Compare configurations within this scan; use longer runs and uncertainty estimates before selecting a final frontier.

## Validation and next step

All 115 runs pass the model accounting checks and keep operator utilization within 100%. The simulation code and adopted machine counts were not changed. Short-run results should identify candidates for a longer comparison; small differences should not be treated as reliable savings without replication uncertainty and full-year checks. Longer runs are particularly important for configurations with high ending WIP or output shortfalls.

## Reproduce and sources

From the project root, run `python3 phase_2_simulation/scan_year3_machine_sensitivity.py`, then `python3 phase_2_simulation/summarize_year3_machine_sensitivity.py`.

| Source | Purpose |
| --- | --- |
| [Scan script](../scan_year3_machine_sensitivity.py) | Exact scenarios, seeds, and simulation settings |
| [Report script](../summarize_year3_machine_sensitivity.py) | Rebuild tables and plot |
| [Raw results](year3_machine_sensitivity_results.json) | All 115 runs, station metrics, and checks |
| [Summary data](year3_machine_sensitivity_summary.json) | Configuration means and station utilization |
| [Model parameters](../lcd_sim/params.py) | Machine counts and equipment prices |

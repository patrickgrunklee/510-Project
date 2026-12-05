# Year 3 extra-machine experiment

This experiment adds one machine/bench at each Year 3 station above 80% utilization in the current presentation table: **9-M, 10-M, and 1-M**. Each addition is tested individually, followed by cumulative additions in descending baseline utilization order: **9-M → 10-M → 1-M**. The adopted 34-machine plan is unchanged.

**Result:** Extra equipment provides little benefit at the current release rate. One extra bench at 10-M reduces average plant flow time by **0.38 minutes (1.16%)**. Adding all three costs **$3,500** and increases average flow time by **3.67 minutes (11.24%)**, with essentially unchanged output. The adopted plan remains at **34 machines/benches**.

## Setup

| Item | Setting |
| --- | --- |
| Replications | 10 for each of 6 configurations; seeds 1–10 |
| Measurement | 50 production weeks after 2 warm-up weeks |
| Releases | Heijunka; same input kit rate and planned product mix in every case |
| Improvements | SPC: 75% lower scrap probabilities; setup times reduced by 75% |
| Changeovers | Staggered workcell setups |
| Maintenance | Breakdowns and planned maintenance enabled; TQM off |
| Operators per shift | Fabrication 7; Assembly 13; unchanged across cases |
| Equipment retained | 3 machines at 6-A; other stations use current Year 3 counts |
| Utilization definition | Processing plus setup / scheduled productive time, averaged across machines at a station |

## Baseline stations selected

| Station | Baseline machines | Saved 8-week utilization used for selection | Added resource price |
| --- | ---: | ---: | ---: |
| 9-M | 6 | 86.79% | $1,500 |
| 10-M | 5 | 85.19% | $1,200 |
| 1-M | 2 | 82.96% | $800 |

All three are manual stations: an additional bench does not add an operator. Prices are project equipment prices, excluding floor space, training, labor, and other operating costs. The experiment assumes the existing operator pool can serve any added bench.

## Individual additions and cumulative results

| Configuration | Total machines | Added equipment cost | Output / demand | Avg flow (min) | P90 flow (min) | Avg WIP (parts) | Flow reduction vs baseline |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Baseline | 34 | $0 | 100.131% | 32.66 | 45.80 | 40.76 | 0.00% |
| +1 at 9-M | 35 | $1,500 | 100.111% | 33.20 | 47.69 | 41.21 | -1.63% |
| +1 at 10-M | 35 | $1,200 | 100.094% | 32.28 | 45.10 | 40.34 | 1.16% |
| +1 at 1-M | 35 | $800 | 100.107% | 32.45 | 45.51 | 40.62 | 0.65% |
| +1 at 9-M and 10-M | 36 | $2,700 | 100.108% | 36.16 | 57.14 | 43.56 | -10.71% |
| +1 at 9-M, 10-M, and 1-M | 37 | $3,500 | 100.109% | 36.34 | 57.97 | 43.72 | -11.24% |

Entries are averages across ten replications. P90 is the mean of each replication’s P90. The first cumulative step (+1 at 9-M) is also an individual case and is simulated once.

## Model-level output

| Configuration | M860: mean output / demand | M970: mean output / demand | M1080: mean output / demand | Lowest model/replication output / demand |
| --- | ---: | ---: | ---: | ---: |
| Baseline | 100.193% | 100.192% | 100.013% | 99.859% |
| +1 at 9-M | 100.202% | 100.186% | 99.949% | 99.763% |
| +1 at 10-M | 100.174% | 100.122% | 99.985% | 99.842% |
| +1 at 1-M | 100.174% | 100.157% | 99.993% | 99.904% |
| +1 at 9-M and 10-M | 100.187% | 100.181% | 99.961% | 99.893% |
| +1 at 9-M, 10-M, and 1-M | 100.182% | 100.154% | 99.995% | 99.855% |

## Utilization at affected stations

| Configuration | 9-M machines | 9-M utilization | 10-M machines | 10-M utilization | 1-M machines | 1-M utilization |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Baseline | 6 | 86.80% | 5 | 85.19% | 2 | 82.96% |
| +1 at 9-M | 7 | 74.40% | 5 | 85.16% | 2 | 82.96% |
| +1 at 10-M | 6 | 86.79% | 6 | 70.99% | 2 | 82.96% |
| +1 at 1-M | 6 | 86.80% | 5 | 85.18% | 3 | 55.36% |
| +1 at 9-M and 10-M | 7 | 74.41% | 6 | 70.98% | 2 | 82.96% |
| +1 at 9-M, 10-M, and 1-M | 7 | 74.40% | 6 | 70.99% | 3 | 55.36% |

## Queue and operator effects

| Configuration | Avg 9-M queue | Avg 10-M queue | Avg 1-M queue | Fab operator utilization | Assembly operator utilization |
| --- | ---: | ---: | ---: | ---: | ---: |
| Baseline | 1.538 | 0.174 | 0.060 | 77.29% | 84.45% |
| +1 at 9-M | 0.283 | 1.420 | 0.060 | 77.28% | 84.43% |
| +1 at 10-M | 1.462 | 0.012 | 0.060 | 77.29% | 84.44% |
| +1 at 1-M | 1.478 | 0.175 | 0.002 | 77.31% | 84.44% |
| +1 at 9-M and 10-M | 0.424 | 0.069 | 0.060 | 77.29% | 84.45% |
| +1 at 9-M, 10-M, and 1-M | 0.432 | 0.071 | 0.002 | 77.31% | 84.45% |

## Why the combined additions slow the line

The queue moves downstream to 11-A. Adding both Assembly benches reduces queues at 9-M and 10-M, but the average 11-A queue rises from 0.23 to 4.17 parts. Its average queue wait rises from 0.28 to 5.16 minutes. Operator waiting also increases with the same 13 Assembly operators. The model requires operators throughout the manual cycle at 9-M and 10-M; 11-A needs an operator for load and unload. These results are consistent with increased operator competition and changed arrival timing shifting congestion downstream. They do not establish that adding equipment must worsen a real plant.

| Configuration | Avg 11-A queue (parts) | Avg 11-A queue wait (min) | 11-A operator wait (min/task request) |
| --- | ---: | ---: | ---: |
| Baseline | 0.228 | 0.282 | 0.033 |
| +1 at 9-M | 0.641 | 0.792 | 0.072 |
| +1 at 10-M | 0.271 | 0.335 | 0.045 |
| +1 at 1-M | 0.216 | 0.267 | 0.032 |
| +1 at 9-M and 10-M | 4.171 | 5.155 | 0.111 |
| +1 at 9-M, 10-M, and 1-M | 4.260 | 5.265 | 0.112 |

The code labels its operator-wait metric “min/part,” but the denominator counts operator requests (including separate load and unload requests at automatic stations). The table labels that measure per request. Average Assembly operator utilization remains about 84.4% in all configurations; timing of operator availability, rather than the average alone, matters.

## Flow-time change uncertainty

Changes below compare the same seed across configurations. A negative change means shorter flow time. The 95% interval uses the ten paired differences and a Student t multiplier of 2.262 (9 degrees of freedom). It reflects simulation replication variability, not uncertainty in input assumptions.

| Configuration | Mean flow change vs baseline (min) | 95% interval (min) |
| --- | ---: | --- |
| +1 at 9-M | +0.531 | +0.223 to +0.839 |
| +1 at 10-M | -0.380 | -0.726 to -0.034 |
| +1 at 1-M | -0.212 | -0.591 to +0.166 |
| +1 at 9-M and 10-M | +3.499 | +2.912 to +4.087 |
| +1 at 9-M, 10-M, and 1-M | +3.673 | +3.346 to +3.999 |

## Interpretation

The 10-M-only improvement is small (about 23 seconds per part). The 1-M-only 95% interval includes zero, so its small apparent improvement is inconclusive. There is no demonstrated production benefit to buying all three benches under these settings.

The input release rate is held constant, so these runs measure performance at planned demand, not maximum production capacity. Extra equipment cannot demonstrate its full throughput potential without a separate higher-release-rate experiment. Small output differences can result from scrap randomness and work crossing the measurement boundaries.

All 60 runs pass the accounting checks and keep operator utilization within 100%. The scenario changes are experimental overrides; the current equipment plan remains unchanged.

## Reproduce and sources

Run `python3 phase_2_simulation/check_year3_extra_machines.py` from the project root.

| Source | Purpose |
| --- | --- |
| [Experiment script](../check_year3_extra_machines.py) | Exact configurations and replication settings |
| [Detailed results](year3_extra_machines_results.json) | All 60 replications, station metrics, output, and checks |
| [Simulation parameters](../lcd_sim/params.py) | Machine counts, staffing, routing, and equipment prices |
| [Current presentation table](machine_counts_utilization_summary.md) | Baseline 8-week utilization used to select stations |

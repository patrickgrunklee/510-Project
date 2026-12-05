# Year 1: 8-A machine reduction validation

**Decision: retain two machines at 8-A in Year 1.** The tested reduction to one is not adopted because the increase in queues, WIP, and flow time is not worth deferring the purchase. Year 1 retains 23 machines/benches (14 Fabrication, 9 Assembly). The results below document the rejected alternative.

## Comparison settings

| Setting | Both configurations |
| --- | --- |
| Replications | 10 per configuration, seeds 1–10 |
| Measurement | 50 production weeks after 2 warm-up weeks |
| Releases | Heijunka, planned Year 1 model mix |
| Setup | Staggered workcell setups; 75% reduction |
| SPC | 75% lower scrap probabilities in both cells |
| Maintenance | Breakdowns and planned maintenance on; TQM off |
| Other resources | Same Year 1 machines, operators, demand, EOQ, and learning |

## Results

| Metric | Before: 2 at 8-A | After: 1 at 8-A |
| --- | ---: | ---: |
| M860: mean output / demand | 100.221% | 100.193% |
| M970: mean output / demand | 100.647% | 100.714% |
| M1080: mean output / demand | 100.990% | 100.969% |
| Total: mean output / demand | 100.581% | 100.585% |
| 8-A utilization | 47.04% | 93.76% |
| 8-A average queue (parts) | 0.10 | 16.39 |
| 8-A average queue wait (min) | 0.18 | 28.98 |
| Average of replication maximum 8-A queues (parts) | 47.10 | 80.20 |
| Plant average flow time (min) | 44.27 | 65.79 |
| Plant P90 flow time (min) | 69.20 | 115.00 |
| Average WIP (parts) | 34.63 | 46.78 |
| Ending WIP (parts) | 46.00 | 55.60 |

Table entries are averages across ten replications; P90 is the average of each replication’s P90.

## Assessment

Each model meets annual demand in every reduced-machine replication. The lowest output/demand ratios are 100.075% for M860, 100.570% for M970, and 100.816% for M1080. Total output is essentially unchanged. All accounting checks pass and operator utilization stays within 100%.

The tradeoff is substantial: average plant flow time rises by 21.52 minutes (48.6%), and average P90 rises by 45.80 minutes (66.2%). Average WIP rises by 12.14 parts (35.1%). At 8-A, average queue wait is about 29 minutes; the largest queue observed across all ten reduced-machine runs is 83 parts. These runs support annual output with one machine; they do not establish weekly service levels, a physical buffer requirement, or tolerance for outages longer than those modeled.

The current plan prioritizes shorter queues and flow time and retains the second machine.

## Cost and equipment plan

| Item | Effect |
| --- | --- |
| Potential Year 1 purchase deferral — rejected | $5,600 at the project price for one 8-A machine |
| Current plan | Buy and retain both 8-A machines from Year 1 |
| Three-year equipment purchase total | No permanent saving from this deferral alone |
| Setup reduction and SPC implementation costs | Unchanged; charged per workstation and per cell |

No reduction is applied automatically. All configurations retain the original Excel counts; explicit machine overrides remain available for experiments.

## Reproduce

Run `python3 phase_2_simulation/check_8a_capacity.py` from the project root. [Detailed results](8a_capacity_comparison_results.json) include every replication, station metric, and accounting check.

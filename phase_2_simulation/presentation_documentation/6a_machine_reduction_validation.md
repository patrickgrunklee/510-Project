# Year 3: 6-A machine reduction validation

**Decision: retain three machines at 6-A in Year 3.** The tested reduction to two is not adopted: keeping the third machine avoids the higher queues, WIP, and flow time. Current plant totals are 23, 28, and 34 machines/benches in Years 1–3. The results below document the rejected alternative.

## Comparison settings

| Setting | Both configurations |
| --- | --- |
| Replications | 10 per configuration, seeds 1–10 |
| Measurement | 50 production weeks after 2 warm-up weeks |
| Releases | Heijunka, planned Year 3 model mix |
| Setup | Staggered workcell setups; 75% reduction |
| SPC | 75% lower scrap probabilities in both cells |
| Maintenance | Breakdowns and planned maintenance on; TQM off |
| Other resources | Same Year 3 machines and operators |

## Results

| Metric | Before: 3 at 6-A | After: 2 at 6-A |
| --- | ---: | ---: |
| M860: mean output / demand | 100.193% | 100.191% |
| M970: mean output / demand | 100.192% | 100.167% |
| M1080: mean output / demand | 100.013% | 99.997% |
| Total: mean output / demand | 100.131% | 100.118% |
| 6-A utilization | 59.99% | 89.91% |
| 6-A average queue (parts) | 0.11 | 4.11 |
| 6-A average queue wait (min) | 0.13 | 4.94 |
| Plant average flow time (min) | 32.66 | 34.98 |
| Plant P90 flow time (min) | 45.80 | 53.66 |
| Average WIP (parts) | 40.76 | 47.54 |
| Ending WIP (parts) | 32.40 | 31.30 |

Table entries are averages across ten replications; P90 is the average of each replication’s P90.

## Assessment

Output is essentially unchanged: mean total output falls by about 0.014 percentage points. Average plant flow time increases by 2.32 minutes (about 7.1%); P90 increases by 7.87 minutes. The average 6-A queue increases to 4.11 parts, and average WIP rises by about 6.79 parts. Ending WIP does not increase on average, providing no sign of runaway accumulation over these full-year runs.

The reduction maintains approximately the same annual output but increases queueing and flow time; the decision is to retain the third machine. It does not guarantee meeting every model’s demand in every replication or every week. With two machines, the worst M1080 replication produces 99.917% of annual demand (about 51 units short); the mean is 99.997%. The original three-machine configuration also has small M1080 shortfalls (worst: 99.859%). All accounting checks pass, and operator utilization stays within 100%.

## Equipment cost effect

| Item | Amount |
| --- | ---: |
| One 6-A machine at project equipment price | $8,000 |
| Avoided Year 3 equipment purchase | $8,000 |
| Setup-reduction and SPC costs | Unchanged: charged per workstation and per cell, respectively |

This is an avoided purchase if the third machine has not been acquired; it is not an assumed resale recovery.

## Reproduce

Run `python3 phase_2_simulation/check_6a_capacity.py` from the project root. The script explicitly compares three versus two machines at 6-A. [Detailed results](6a_capacity_comparison_results.json) contain all station metrics and checks for each replication.

## Regression checks

The two-machine change does not apply to the original no-SPC scenario: an existing 8-week throughput regression test falls below its 97% demand threshold with two machines and no SPC (M860: 95.30%). `get_scenario` retains three machines in Year 3 for all scrap configurations unless explicitly overridden.

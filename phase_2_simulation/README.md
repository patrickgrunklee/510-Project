# LCD plant simulation (SimPy)

An Arena-style discrete-event model of the Phase 1 LCD plant plan. It covers:
- part flow along `../precedence_diagram.png`: Separate after 1-M and 2-M, and Match of the three sub-assemblies before 7-M (M860) or 8-A (M970/M1080),
- two mixed-model cells (Fab WS 1–8, Assembly WS 9–12),
- EOQ lots,
- cross-trained operator pools,
- scrap, planned maintenance and breakdowns.

## Current equipment plan

Retain the original machine counts: **23 in Year 1, 28 in Year 2, and 34 in Year 3**. This includes **two machines at 8-A in Year 1** and **three at 6-A in Year 3**. Both reductions were tested and rejected because the equipment savings did not justify higher queues, WIP, and flow time. SPC and the 75% setup-time reduction remain in place.

See the [current machine/utilization tables](presentation_documentation/machine_counts_utilization_summary.md). The [8-A comparison](presentation_documentation/8a_machine_reduction_validation.md) and [6-A comparison](presentation_documentation/6a_machine_reduction_validation.md) are retained as evaluated alternatives, not the current plan.

Individual-display SPC copy: [PNG](outputs/photos/year3_individual_flow_time_spc.png) · [SVG](outputs/photos/year3_individual_flow_time_spc.svg). One point per completed display with individuals control limits; the original hourly chart is retained. Rebuild with `python3 phase_2_simulation/export_year3_individual_spc.py`.

Weighted presentation chart: [Year 3 volume-weighted flow time](outputs/photos/year3_weighted_flow_time.png) ([SVG](outputs/photos/year3_weighted_flow_time.svg)); hourly means weighted by completed volume. Rebuild with `python3 phase_2_simulation/export_year3_weighted_flow_time.py`.

Presentation chart: [Year 3 flow-time control charts](presentation_documentation/year3_flow_time_spc_presentation.md), with PNG and SVG exports. The notebook’s Section 10 shows this simplified view; detailed SPC diagnostics remain below it.

## Run it
```bash
pip install -r requirements.txt
jupyter notebook lcd_simulation.ipynb      # or open it in VS Code
```
A full run of the notebook takes about 2 min. Replications run in parallel.

Quick use from Python:
```python
from lcd_sim.params import get_scenario
from lcd_sim.stats import run, run_replications
from lcd_sim import plots as P

res = run(get_scenario(3))                       # one replication, Year 3 plan
res.bottlenecks(); res.stations; res.operators; res.scrap
P.plot_wave_levels(res); P.plot_block_diagram(res)   # daily stacked queue bars; precedence block view

reps, summary = run_replications(get_scenario(3, operators={"Fab": 8}), n=10, n_jobs=8)
```

## Files
| File | What it holds |
|---|---|
| `lcd_sim/params.py` | All input data: routing, scrap, efficiency, maintenance, machines and operators per year, EOQ, demand. Also the precedence segments, the Phase 1 scrap factors, and the `Scenario` switches. |
| `lcd_sim/model.py` | The SimPy model: lot release, Separate/Match, lot gates, machines, operator pools, scrap decide, failures. |
| `lcd_sim/stats.py` | Reports: utilization and capacity per station, machine and operator; scrap; flow time; replication CIs. |
| `lcd_sim/plots.py` | Charts: wave levels (daily stacked queue bars by model), WIP, resource states, utilization vs Phase 1, operator Gantt and heatmap, scrap Pareto, precedence block diagram. |
| `lcd_sim/experiments.py` | Scenario comparisons: maintenance, operator sweep, capacity what-ifs, Years 1–3. |
| `lcd_simulation.ipynb` | The working notebook. |
| `phase2_assumptions_simulation.ipynb` | Executed simulation of `phase2_assumptions.md`: station-wide setup teams, mixed products, and ten-replication policy comparisons. |
| `phase2_assumptions_comparison.csv` | Mean KPIs exported by the assumptions notebook. |
| `scan_year3_machine_sensitivity.py` | Small Year 3 scan: baseline plus individual ±1-machine changes, 23 configurations × 5 replications. |
| [Small machine sensitivity scan](presentation_documentation/year3_machine_sensitivity_summary.md) | Equipment costs, utilization, output, WIP, flow time, and plots; screening only. |
| `check_year3_extra_machines.py` | Experimental individual and cumulative additions at Year 3 stations above 80% utilization; ten full-year replications per configuration. |
| [Extra-machine experiment](presentation_documentation/year3_extra_machines_experiment.md) | Results for 9-M, 10-M, and 1-M additions; adopted equipment plan unchanged. |
| [Year 3 total-WIP SPC chart](outputs/photos/year3_total_wip_spc.png) | Single-panel total WIP individuals chart with blue/red dots inside/outside the control limits and the 23.17-item theoretical SWIP benchmark; [SVG](outputs/photos/year3_total_wip_spc.svg), [observations](presentation_documentation/year3_total_wip_spc_data.csv), and [statistics](presentation_documentation/year3_total_wip_spc_stats.json). Regenerate with `python export_year3_wip_spc.py`. |
| [Year 3 setup Gantt chart](outputs/photos/year3_setup_gantt.png) | Actual machine-state timeline for all six machines at 5-A: one measured week and a close-up of staggered M1080 lot setups, labeled with duration and operator. Current heijunka/workcell/SPC plan, seed 1, two warm-up weeks; [SVG](outputs/photos/year3_setup_gantt.svg), [setup timings for all stations](presentation_documentation/year3_setup_timing.csv), [machine intervals](presentation_documentation/year3_machine_state_timeline.csv), and [run details](presentation_documentation/year3_setup_gantt_stats.json). Regenerate with `python export_year3_setup_gantt.py`. |

The total-WIP chart uses the current 34-machine Year 3 heijunka plan (seed 1), staggered workcell setups, SPC scrap multiplier 0.25, and enabled breakdowns/maintenance: two warm-up weeks followed by eight measured weeks, sampled every five productive minutes. Mean sampled WIP is **40.88 items**, versus a **23.17-item theoretical SWIP reference (1.76×)**; the exact time-average WIP is 40.87. Observed WIP ranges from 24 to 165 items. Individuals limits are 35.53–46.23, estimated using consecutive moving ranges. Total WIP counts live component/assembly items, including queues and matching pools. The original-routing SWIP reference excludes efficiency, learning, scrap, setups, and waiting allowances; it is not a finished-display-equivalent inventory, a specification, or an enforced cap. Strong serial correlation (lag 1 ≈ 0.986) makes these limits descriptive; crossings are not independent statistical-control signals. The notebook includes the chart under Section 4.

## Scenario switches (`get_scenario(year, ...)`)
| Switch | Default | What it does |
|---|---|---|
| `machines={"9-M": 7}` | Phase 1 count | Override the number of machines at a station. |
| `operators={"Fab": 8}` | Phase 1 crew | Override the crew per shift for a cell. |
| `run_weeks`, `warmup_weeks` | 8, 2 | Run length and warm-up. |
| `release_mode` | `"continuous"` | `"continuous"`: evenly spaced kits in product runs with lot gates. `"batch"`: whole-lot arrivals. `"cyclic"`: M860 → M970 → M1080 one kit at a time, global FIFO station queues, and no lot gates. `"heijunka"`: like `"cyclic"`, but the model order is a deterministic level sequence weighted by planned kit volume (see Experiment 3). |
| `seed` | 1 | Random seed. |
| `scrap_on`, `scrap_scale` | True, 1.0 | Turn scrap on or off. The assumptions notebook uses `scrap_scale=0.25` for SPC in both cells (75% lower scrap probabilities). Scrap allowances and kit arrival spacing are recalculated. |
| `failures_on`, `pm_on` | True, True | Breakdowns and planned maintenance. |
| `failure_mode` | `"count"` | `"count"` = every N parts. `"time"` = EXPO(MTBF) wall-clock. |
| `tqm` | False | Cuts repair and PM time by 75%. |
| `setup_scope` | `"machine"` | `"machine"`: setup when an individual machine changes model. `"station"`: Phase 1 one-setup convention with lot gates. `"workcell"`: station-group team setup once per product lot, with mixed cyclic arrivals. |
| `setup_staggered` | `True` | For `setup_scope="workcell"`: each machine sets up for a new lot by itself when it frees up (one operator, per-machine setup time) and runs the part straight after; other machines keep working and a machine under repair delays only itself. `False` = the original whole-station group setup (station drains, every machine idle, crew sets up together). |
| `setup_crew` | `{}` | For `setup_scope="workcell"`, operators reserved per station, defaulting to machine count. Example: `{"5-A": 3}`. Elapsed setup = machine count × effective setup time / crew. Crew cannot exceed the cell pool. |
| `op_priority={"1-M": -1}` | none | Seize priority for operators. A lower number is served first. |
| `repair_uses_operator` | False | Repairs and PM tie up a line operator. |
| `move_time` | 0 | Minutes to move a part between stations (material handling). |

## Modeling assumptions (to confirm)
1. **Process times are deterministic.** Each part's time is (load + cycle × learning + unload) / efficiency. Setup / efficiency is charged when a machine starts a lot of a different model. Learning is 0.99^(year−1).
   Setup inputs at every station are 25% of the original project values (a 75% reduction) for every model. Zero setup inputs remain zero. The earlier reductions at 3-A, 4-A, 5-A, 8-A, and 11-A have not been applied a second time.
2. **Flow follows the precedence diagram.**
   - A lot launches `ceil(EOQ × f₁₋ₘ)` component kits at 1-M.
   - **After 1-M** the kit separates into a keyboard (→ 4-A) and an LCD/PCB set (→ 2-M).
   - **After 2-M** that separates into a power strip/PCB/LCD branch (→ 3-A → 5-A) and a backlight/sensor branch (→ 6-A).
   - Each branch is sent `ceil(EOQ × f)` items, where *f* is the Phase 1 scrap factor (`Prod Req` sheet), so enough survive to make EOQ good units.
   - Components beyond a branch's need are counted as **spare**.
   - **Match:** one keyboard, one power-strip/PCB/LCD and one backlight sub-assembly become one display assembly → 7-M (M860) or 8-A (M970/M1080), oldest first (FIFO). In **cyclic/heijunka unit flow** they only need the same **model** (any lot; parts are interchangeable within a model), with one pool per model and sub-assembly type. In **lot-gated product runs** they must come from the same lot, and leftovers at lot end are counted as **unmatched**. Unit flow details: The display is credited to the lot of its power sub-assembly, the pacing branch. If that lot already has its planned assemblies, the next open lot of the model gets it. If no lot needs it, the oldest complete set goes to spare stock (**unmatched**).
   - **Kit pull** (cyclic/heijunka only; `kit_pull=True`, `pull_margin=0`): at each Separate, a keyboard or backlight is built only when that branch's pipeline for the model (in process + pooled) is fewer than `pull_margin` items ahead of the power-strip pipeline (power strips + LCD/PCB sets not yet split). Otherwise the kit component is kept as a **spare**. The per-lot keyboard/backlight quotas are lifted (any kit may supply one), so the pull rule alone sets the balance. This stops the shorter, lower-scrap branches from over-producing, so pooled stock and match wait stay small.
3. **Scrap** is a Bernoulli draw after each operation, at the station × model rate, and removes only the item at that station (e.g. one keyboard).
4. **Failures are count-based and non-preemptive.**
   - PM happens every *PM frequency* parts.
   - Breakdowns happen every `MTBF × 60 / average minutes per part` parts, with the average weighted by the launched mix.
   - The machine finishes its part before going down.
   - Repairs use maintenance staff, not line operators, unless `repair_uses_operator=True`.
5. **One lot per station at a time.** A station finishes every surviving part of its current lot before it starts the next lot, in release order. Lots still pipeline across stations.
6. **Operators** are a FIFO pool per cell, sized at the crew per shift.
   - Manual benches hold the operator for setup and the whole cycle.
   - Automatic machines hold the operator only for setup, load and unload.
7. **Only productive time is simulated** (2 × 7.5 h shifts, 5 days, 50 weeks, so 4,500 min/week). WIP carries over between shifts.
   All machines and crew positions accrue scheduled hours for the complete horizon, independent of arrivals or finished output. The assumptions notebook separates scheduled labor into busy/idle hours and scheduled machine hours into all six machine states. Year 3 has 300 scheduled labor-hours and 510 scheduled machine-hours per productive day. Crew positions are staffed on both shifts; the same individual is not assumed to work both shifts. The current run remains production-plan paced rather than an unlimited-work capacity test.
8. **Kits arrive one at a time** at a constant interval based on planned annual kit volume (about 1.020 productive minutes in Year 3). Product runs retain their EOQ quantities and mixed-model lot sequence. The next run starts after the previous run's last kit arrival plus one interval; it does not wait for downstream completion. `release_mode="batch"` restores whole-lot releases at even intervals. No WIP cap is imposed.
   Part flow time starts at its individual kit arrival. Split components inherit that timestamp; a matched assembly uses the oldest constituent kit's timestamp. Lot flow time still starts at the first kit in the lot.
9. **Buffers are unbounded** (no blocking) and moves are instantaneous by default.
10. **Planned yields** (EOQ / kits) are 78.3% / 85.3% / 83.5%, the same as in the Phase 1 report. Because scrap is random, a lot can fall a few units short of EOQ (on average lots deliver 99.4% of EOQ).

## Experiment 2: single-unit product rotation
Notebook section 15 uses `get_scenario(3, release_mode="cyclic")`. One kit arrives every 1.020 productive minutes, in strict M860/M970/M1080 order. This keeps the total kit arrival rate but changes the arrival mix to equal thirds. Demand targets are unchanged.

Stations serve arrived units FIFO across all products. Parallel machines may process different products simultaneously; an idle machine already configured for the next unit's model is preferred. Every machine pays the destination model's setup time whenever its model changes, including the first setup. The existing zero setup inputs and 75% reductions still apply. There is no resequencing to form product batches and no WIP cap.

Per-model EOQ groups remain only as scrap-planning and component-matching records: matching units assemble as soon as components are available within their record, with no wait for the whole group. These records impose no arrival or station gates. They preserve the existing split quantities and surplus accounting. Growing WIP under the unbounded arrival policy indicates overload; an eight-week average then describes that window, not steady state.

## Experiment 3: levelled (heijunka) kit release
`get_scenario(3, release_mode="heijunka", setup_scope="workcell")` keeps everything from Experiment 2 (one kit every 1.020 productive minutes, global FIFO stations, no lot gates, workcell setups) but replaces the equal 1-2-3 rotation with a deterministic sequence weighted by each model's planned kit volume (`launch_qty × lots/yr`: about 37% M860, 30% M970, 34% M1080 in Year 3).

The sequence uses goal chasing: before kit *k*, each model's target is *k* × its kit share, and the model furthest behind its target is released (ties in M860/M970/M1080 order). Every prefix of the sequence is within one kit of the ideal mix, so each model's kits, and therefore its good output, arrive at an even rate that matches its own demand. The cyclic rotation sends each model a third of the kits, so it under-builds M860 (~90% of demand) and over-builds M970 (~113%).

Year 3, 8 replications × 20 measured weeks, weekly output as % of each model's weekly demand:

| Release | Model | Avg | Worst week | Best week | Std (pts) | Weeks ≥ 97% | Avg WIP |
|---|---|---|---|---|---|---|---|
| Continuous product runs (default) | M860 | 99.8% | 57.9% | 120.9% | 20.3 | 63% | 1,012 |
| | M970 | 101.1% | 70.8% | 124.9% | 12.0 | 70% | |
| | M1080 | 98.1% | 78.6% | 120.4% | 12.2 | 65% | |
| Cyclic 1-2-3 + workcell | M860 | 89.8% | 83.4% | 95.3% | 1.7 | 0% | 198 |
| | M970 | 112.9% | 106.0% | 120.3% | 2.0 | 100% | |
| | M1080 | 99.2% | 93.6% | 104.0% | 1.7 | 93% | |
| **Heijunka + workcell** | M860 | 99.7% | 93.9% | 103.6% | 1.6 | 96% | 195 |
| | M970 | 99.7% | 95.3% | 103.7% | 1.4 | 99% | |
| | M1080 | 99.5% | 95.1% | 103.6% | 1.4 | 96% | |

The release order is fully deterministic. The remaining week-to-week variation comes from random scrap and failures. Averages sit just under 100% because lots deliver ~99.4% of EOQ on average (assumption 10). Tests: `tests/test_heijunka.py`.

The table above was measured before the 75% setup cut was extended to every station and before SPC (`scrap_scale=0.25`). `heijunka_simulation.ipynb` reruns the comparison under the current inputs (10 replications × 8 weeks, mean weekly output as % of each model's demand):

| Policy | M860 | M970 | M1080 | Avg WIP | Flow time |
|---|---|---|---|---|---|
| Cyclic + workcell, no SPC | 89.9% | 112.7% | 99.4% | 180 | 1.6–2.1 h |
| Cyclic + workcell, SPC | 93.1% | 110.0% | 98.3% | 72 | 0.8–1.1 h |
| Heijunka + workcell, no SPC | 99.9% | 99.8% | 99.5% | 175 | 1.6–2.0 h |
| **Heijunka + workcell, SPC** | **100.1%** | **100.1%** | **99.8%** | **70** | **0.8–1.0 h** |

## Validation
In the notebook (section 8), the historical Phase 1 check runs with whole-lot arrivals (`release_mode="batch"`), failures and PM off, and `setup_scope="station"`. Under those settings:
- **Year 3** station utilizations match Phase 1 Table 2.3.1 within ±1.2 points.
- **Lots** deliver about EOQ good units.
- **Accounting:** there are zero lot-integrity violations, and every closed lot has nothing left owed at any station.

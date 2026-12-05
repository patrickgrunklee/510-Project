"""Compare individual/cumulative additions at Year 3 stations above 80% utilization.

Run from the project root: python3 phase_2_simulation/check_year3_extra_machines.py
The adopted equipment plan is not changed.
"""
import json
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

from lcd_sim.params import MACHINES, get_scenario
from lcd_sim.stats import run

ROOT = Path(__file__).resolve().parent
CASES = {
    'Baseline': {},
    '+1 at 9-M': {'9-M': 7},
    '+1 at 10-M': {'10-M': 6},
    '+1 at 1-M': {'1-M': 3},
    '+1 at 9-M and 10-M': {'9-M': 7, '10-M': 6},
    '+1 at 9-M, 10-M, and 1-M': {'9-M': 7, '10-M': 6, '1-M': 3},
}


def simulate_case(task):
    name, seed = task
    sc = get_scenario(3, machines=CASES[name], release_mode='heijunka',
                      setup_scope='workcell', scrap_scale=0.25,
                      run_weeks=50, warmup_weeks=2, seed=seed, keep_logs=False)
    r = run(sc)
    assert all(v == 0 for k, v in r.checks.items() if 'must be 0' in k), r.checks
    assert r.checks['max operator utilization (<= 1)'] <= 1 + 1e-9
    return {'case': name, 'seed': seed, 'machines': sc.machines,
            'operators': sc.operators, 'throughput': r.throughput.to_dict(orient='index'),
            'stations': r.stations.to_dict(orient='index'),
            'kpis': r.kpis, 'checks': r.checks}


if __name__ == '__main__':
    assert MACHINES[3]['6-A'] == 3 and sum(MACHINES[3].values()) == 34
    tasks = [(name, seed) for name in CASES for seed in range(1, 11)]
    results = []
    with ProcessPoolExecutor(max_workers=4) as pool:
        futures = [pool.submit(simulate_case, task) for task in tasks]
        for f in as_completed(futures):
            row = f.result()
            results.append(row)
            print(f"Completed {len(results)}/{len(tasks)}: {row['case']}, seed {row['seed']}", flush=True)
    results.sort(key=lambda row: (list(CASES).index(row['case']), row['seed']))
    out = ROOT / 'presentation_documentation/year3_extra_machines_results.json'
    out.write_text(json.dumps(results, indent=2, default=str))
    print(f'Saved {out}', flush=True)

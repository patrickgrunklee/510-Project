"""Small Year 3 one-station-at-a-time machine sensitivity scan.

Run: python3 phase_2_simulation/scan_year3_machine_sensitivity.py
Five replications, eight measured weeks, two warm-up weeks. Experimental only.
"""
import json
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
from lcd_sim.params import MACHINES, STATIONS, STATION_INFO, get_scenario
from lcd_sim.stats import run

ROOT = Path(__file__).resolve().parent
CASES = {'Baseline': {}}
for station in STATIONS:
    count = MACHINES[3][station]
    if count > 1:
        CASES[f'-1 at {station}'] = {station: count - 1}
    CASES[f'+1 at {station}'] = {station: count + 1}


def simulate_case(task):
    name, seed = task
    sc = get_scenario(3, machines=CASES[name], release_mode='heijunka',
                      setup_scope='workcell', scrap_scale=0.25,
                      run_weeks=8, warmup_weeks=2, seed=seed, keep_logs=False)
    result = run(sc)
    assert all(v == 0 for k, v in result.checks.items() if 'must be 0' in k), result.checks
    assert result.checks['max operator utilization (<= 1)'] <= 1 + 1e-9
    return {'case': name, 'seed': seed, 'machines': sc.machines,
            'equipment_cost': sum(sc.machines[w] * STATION_INFO[w]['cost'] for w in STATIONS),
            'operators': sc.operators,
            'throughput': result.throughput.to_dict(orient='index'),
            'stations': result.stations.to_dict(orient='index'),
            'kpis': result.kpis, 'checks': result.checks}


if __name__ == '__main__':
    assert len(CASES) == 23
    results = []
    tasks = [(name, seed) for name in CASES for seed in range(1, 6)]
    with ProcessPoolExecutor(max_workers=4) as pool:
        futures = [pool.submit(simulate_case, task) for task in tasks]
        for f in as_completed(futures):
            row = f.result()
            results.append(row)
            if len(results) % 5 == 0:
                print(f'Completed {len(results)}/{len(tasks)} runs', flush=True)
    results.sort(key=lambda row: (list(CASES).index(row['case']), row['seed']))
    out = ROOT / 'presentation_documentation/year3_machine_sensitivity_results.json'
    out.write_text(json.dumps(results, indent=2, default=str))
    print(f'Saved {out}', flush=True)

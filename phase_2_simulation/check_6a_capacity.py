import sys,json
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor, as_completed
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
from lcd_sim.params import get_scenario
from lcd_sim.stats import run

def simulate_case(case):
    machines,seed=case
    sc=get_scenario(3,machines={'6-A':machines},release_mode='heijunka',setup_scope='workcell',scrap_scale=0.25,run_weeks=50,warmup_weeks=2,seed=seed,keep_logs=False)
    r=run(sc)
    assert all(v==0 for k,v in r.checks.items() if 'must be 0' in k),r.checks
    assert r.checks['max operator utilization (<= 1)']<=1+1e-9
    return {'machines_6a':machines,'seed':seed,'throughput':r.throughput.to_dict(orient='index'),'stations':r.stations.to_dict(orient='index'),'kpis':r.kpis,'checks':r.checks}

if __name__=='__main__':
    cases=[(n,s) for n in (3,2) for s in range(1,11)]
    results=[]
    with ProcessPoolExecutor(max_workers=4) as pool:
        futures=[pool.submit(simulate_case,c) for c in cases]
        for f in as_completed(futures):
            r=f.result(); results.append(r)
            print(f"Completed {len(results)}/20: 6-A={r['machines_6a']}, seed={r['seed']}, demand={r['throughput']['Total']['% of demand']:.4%}",flush=True)
    results.sort(key=lambda r:(-r['machines_6a'],r['seed']))
    (ROOT/'presentation_documentation/6a_capacity_comparison_results.json').write_text(json.dumps(results,indent=2,default=str))

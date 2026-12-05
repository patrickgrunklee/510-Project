"""Export the Year 3 hourly, part-volume-weighted flow-time chart."""
import json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from lcd_sim.params import MODELS, get_scenario
from lcd_sim.stats import run
from lcd_sim import plots as P

ROOT = Path(__file__).resolve().parent


def main():
    sc = get_scenario(3, release_mode='heijunka', setup_scope='workcell',
                      scrap_scale=0.25, seed=1, run_weeks=8, warmup_weeks=2, keep_logs=False)
    assert sum(sc.machines.values()) == 34
    res = run(sc)
    assert all(v == 0 for k, v in res.checks.items() if 'must be 0' in k)
    table = P.volume_weighted_flow_time(res)
    f = res.flow.copy()
    f['Hour'] = ((f.Done - sc.warmup_min) // 60).astype(int)
    by_model = f.groupby(['Hour', 'Model'])['Flow time (hr)'].agg(['count', 'mean'])
    weighted = (by_model['count'] * by_model['mean'] * 60).groupby('Hour').sum() / by_model['count'].groupby('Hour').sum()
    assert np.allclose(table.loc[weighted.index, 'Mean_flow_min'], weighted)
    assert table.Displays.sum() == len(f)
    overall = f['Flow time (hr)'].mean() * 60
    assert np.isclose(np.average(table.Mean_flow_min.dropna(), weights=table.loc[table.Mean_flow_min.notna(), 'Displays']), overall)
    out = ROOT / 'presentation_documentation'
    photos = ROOT / 'outputs' / 'photos'
    photos.mkdir(parents=True, exist_ok=True)
    fig = P.plot_volume_weighted_flow_time(res)
    fig.savefig(photos / 'year3_weighted_flow_time.png', dpi=240)
    fig.savefig(photos / 'year3_weighted_flow_time.svg')
    plt.close(fig)
    models = {m: {'finished': int((f.Model == m).sum()), 'mean_min': float(f.loc[f.Model == m, 'Flow time (hr)'].mean()*60)} for m in MODELS}
    data = {'overall_mean_min': overall, 'finished': len(f), 'models': models,
            'bin_minutes': 60, 'seed': 1, 'measurement_weeks': 8, 'warmup_weeks': 2,
            'hourly': table.reset_index().replace({np.nan: None}).to_dict(orient='records')}
    (out / 'year3_weighted_flow_time_data.json').write_text(json.dumps(data, indent=2))
    print(f'Weighted mean: {overall:.4f} min; {len(f):,} finished displays; hourly weighting verified.')


if __name__ == '__main__':
    main()

"""Export the current Year 3 flow-time chart for slides (PNG and SVG)."""
import json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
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
    out = ROOT / 'presentation_documentation'
    photos = ROOT / 'outputs' / 'photos'
    photos.mkdir(parents=True, exist_ok=True)
    fig = P.plot_flow_time_spc_presentation(res)
    fig.savefig(photos / 'year3_flow_time_spc_presentation.png', dpi=240)
    fig.savefig(photos / 'year3_flow_time_spc_presentation.svg')
    plt.close(fig)
    spc = P.flow_time_spc(res)
    # Presentation must preserve all observations and include every peak.
    validation_fig = P.plot_flow_time_spc_presentation(res)
    for ax, model in zip(validation_fig.axes, MODELS):
        d = spc[spc.Model == model]
        trace = ax.lines[-1]
        assert len(trace.get_ydata()) == len(d)
        assert abs(max(trace.get_ydata()) - d.x.max()*60) < 1e-9
        assert ax.get_ylim()[1] >= d.x.max()*60
    plt.close(validation_fig)
    summary = {}
    for model in MODELS:
        d = spc[spc.Model == model]
        summary[model] = {'Displays': len(d), 'Mean (min)': d.x.mean()*60,
                          'P90 (min)': d.x.quantile(.9)*60,
                          'LCL (min)': d['-3σ'].iloc[0]*60,
                          'UCL (min)': d['+3σ'].iloc[0]*60}
    (out / 'year3_flow_time_spc_presentation_stats.json').write_text(json.dumps(summary, indent=2))
    print(json.dumps(summary, indent=2))


if __name__ == '__main__':
    main()

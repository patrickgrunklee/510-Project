"""Export a pooled Year 3 individuals chart with one point per finished display."""
import json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from lcd_sim.params import get_scenario
from lcd_sim.stats import run
from lcd_sim import plots as P

ROOT = Path(__file__).resolve().parent


def main():
    sc = get_scenario(3, release_mode='heijunka', setup_scope='workcell',
                      scrap_scale=0.25, run_weeks=8, warmup_weeks=2, seed=1, keep_logs=False)
    res = run(sc)
    assert sum(sc.machines.values()) == 34
    assert all(v == 0 for k, v in res.checks.items() if 'must be 0' in k)
    d = P.pooled_flow_time_spc(res)
    assert len(d) == len(res.flow) and d.Part.nunique() == len(d)
    assert d.MR.notna().sum() == len(d) - 1
    assert np.allclose(d.MR.dropna(), np.abs(np.diff(d.Flow_min)))
    assert np.isclose(d.attrs['mean_min'], res.throughput.loc['Total', 'Avg flow time (hr)'] * 60)
    fig = P.plot_pooled_flow_time_spc(res)
    assert sum(len(collection.get_offsets()) for collection in fig.axes[0].collections) == len(d)
    assert len(fig.axes) == 1
    out = ROOT / 'presentation_documentation'
    photos = ROOT / 'outputs' / 'photos'
    photos.mkdir(parents=True, exist_ok=True)
    fig.savefig(photos / 'year3_individual_flow_time_spc.png', dpi=240)
    fig.savefig(photos / 'year3_individual_flow_time_spc.svg', dpi=240)
    plt.close(fig)
    data = dict(d.attrs)
    data.update(displays=len(d), moving_ranges=int(d.MR.notna().sum()),
                signals=int(d.I_signal.sum()), mr_signals=int(d.MR_signal.sum()),
                measurement_weeks=8, warmup_weeks=2, seed=1,
                rule='Beyond 3-sigma individuals limits; moving range above D4*MRmean (D4=3.267).',
                interpretation='Pooled mixed-model descriptive I-MR chart; model differences and serial correlation affect limits. Not evidence of statistical control or a specification band.')
    (out / 'year3_individual_flow_time_spc_stats.json').write_text(json.dumps(data, indent=2))
    print(json.dumps(data, indent=2))


if __name__ == '__main__':
    main()

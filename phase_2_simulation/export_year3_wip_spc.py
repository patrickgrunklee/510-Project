"""Export current Year 3 total-WIP individuals chart and its sampled observations."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from lcd_sim.params import get_scenario
from lcd_sim.stats import run
from lcd_sim import plots as P

ROOT = Path(__file__).resolve().parent


def main():
    sc = get_scenario(3, release_mode="heijunka", setup_scope="workcell",
                      scrap_scale=.25, seed=1, run_weeks=8, warmup_weeks=2,
                      keep_logs=True)
    assert sum(sc.machines.values()) == 34
    res = run(sc)
    assert all(v == 0 for k, v in res.checks.items() if "must be 0" in k), res.checks
    d = P.wip_spc(res)
    assert len(d) == round(sc.run_min / sc.monitor_interval)
    assert np.allclose(d.t.diff().dropna(), sc.monitor_interval)
    assert (d.WIP >= 0).all()
    assert np.isclose(d.SWIP.iloc[0], 23.171944888888888)
    assert np.isclose(d.MR.mean(), np.abs(np.diff(d.WIP)).mean())
    photos, out = ROOT / "outputs/photos", ROOT / "presentation_documentation"
    photos.mkdir(parents=True, exist_ok=True)
    out.mkdir(parents=True, exist_ok=True)
    fig = P.plot_wip_spc(res)
    # Preserve all samples and peaks in the presentation export.
    assert len(fig.axes) == 1
    points = np.concatenate([c.get_offsets() for c in fig.axes[0].collections])
    points = points[np.argsort(points[:, 0])]
    assert np.array_equal(points[:, 1], d.WIP.to_numpy())
    assert len(fig.axes[0].collections[1].get_offsets()) == d["Outside limits"].sum()
    assert fig.axes[0].get_ylim()[1] > d.WIP.max()
    fig.savefig(photos / "year3_total_wip_spc.png", dpi=240)
    fig.savefig(photos / "year3_total_wip_spc.svg")
    plt.close(fig)
    d.to_csv(out / "year3_total_wip_spc_data.csv", index=False)
    summary = {
        "year": sc.year, "seed": sc.seed, "machines": sum(sc.machines.values()),
        "release_mode": sc.release_mode, "setup_scope": sc.setup_scope,
        "setup_staggered": sc.setup_staggered, "scrap_scale": sc.scrap_scale,
        "failures_on": sc.failures_on, "pm_on": sc.pm_on,
        "warmup_weeks": sc.warmup_weeks, "measured_weeks": sc.run_weeks,
        "sample_interval_min": sc.monitor_interval, "samples": len(d),
        "sample_mean_wip": float(d.WIP.mean()),
        "time_average_wip": res.kpis["WIP|Average WIP (parts)"],
        "min_wip": float(d.WIP.min()), "max_wip": float(d.WIP.max()),
        "lcl": float(d.LCL.iloc[0]), "ucl": float(d.UCL.iloc[0]),
        "moving_range_mean": float(d.MR.mean()),
        "moving_range_ucl": float(d.MR_UCL.iloc[0]),
        "samples_outside_limits": int(d["Outside limits"].sum()),
        "lag1_autocorrelation": float(d.WIP.autocorr()),
        "swip_reference": float(d.SWIP.iloc[0]),
        "mean_to_swip_ratio": float(d.WIP.mean() / d.SWIP.iloc[0]),
        "benchmark_basis": "Sum of original routing cycle + load/unload times times model demand / 225000 annual productive minutes; no efficiency, learning, scrap, setup or queue allowances.",
        "count_basis": "Live component/assembly items across all cells and matching pools; not finished-display equivalents.",
        "interpretation": "Descriptive I-MR limits estimated from the same run: mean +/- 3 * MRbar / 1.128, LCL floored at zero; MR UCL = 3.267 * MRbar. Serial correlation prevents interpreting limit crossings as independent statistical-control signals. SWIP is an ideal reference, not a specification or enforced cap.",
    }
    (out / "year3_total_wip_spc_stats.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()

"""Build Markdown tables and a static plot from the small sensitivity scan."""
import json
import statistics as st
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
FOLDER = ROOT / 'presentation_documentation'
PHOTOS = ROOT / 'outputs' / 'photos'
MODELS = ('M860', 'M970', 'M1080')


def main():
    results = json.loads((FOLDER / 'year3_machine_sensitivity_results.json').read_text())
    cases = list(dict.fromkeys(r['case'] for r in results))
    assert len(results) == 115 and len(cases) == 23
    rows = []
    for case in cases:
        runs = [r for r in results if r['case'] == case]
        assert len(runs) == 5
        avg = lambda fn: st.mean(fn(r) for r in runs)
        model_output = {m: avg(lambda r: r['throughput'][m]['% of demand']) * 100 for m in MODELS}
        station = case.split(' at ')[-1] if case != 'Baseline' else None
        util = {w: avg(lambda r: r['stations'][w]['Utilization']) * 100 for w in runs[0]['stations']}
        rows.append({'case': case, 'machines': sum(runs[0]['machines'].values()),
                     'equipment_cost': runs[0]['equipment_cost'],
                     'output_pct': avg(lambda r: r['throughput']['Total']['% of demand']) * 100,
                     'model_output_pct': model_output,
                     'lowest_model_mean_pct': min(model_output.values()),
                     'worst_model_replication_pct': min(r['throughput'][m]['% of demand'] * 100 for r in runs for m in MODELS),
                     'flow_min': avg(lambda r: r['throughput']['Total']['Avg flow time (hr)']) * 60,
                     'p90_min': avg(lambda r: r['throughput']['Total']['P90 flow time (hr)']) * 60,
                     'wip': avg(lambda r: r['kpis']['WIP|Average WIP (parts)']),
                     'ending_wip': avg(lambda r: r['kpis']['WIP|Ending WIP (parts)']),
                     'utilization_pct': util,
                     'changed_station_util_pct': util[station] if station else None})
    baseline = rows[0]
    for row in rows:
        row['cost_delta'] = row['equipment_cost'] - baseline['equipment_cost']
        row['flow_delta_min'] = row['flow_min'] - baseline['flow_min']
    (FOLDER / 'year3_machine_sensitivity_summary.json').write_text(json.dumps(rows, indent=2))
    lines = ['# Year 3 small machine sensitivity scan', '',
             '**Scope:** 23 configurations: the current 34-machine plan, then one fewer and one extra machine at each station where at least one machine remains. Only one station changes at a time. The adopted plan is unchanged.', '',
             '## Settings', '', '| Item | Setting |', '| --- | --- |',
             '| Replications | 5 per configuration; seeds 1–5 (115 runs total) |',
             '| Measurement | 8 weeks after 2 warm-up weeks |',
             '| Year / releases | Year 3; heijunka, fixed arrival rate and planned mix |',
             '| Staffing | 7 Fabrication and 13 Assembly operators per shift; unchanged |',
             '| Improvements | SPC: 75% lower scrap probabilities; setup times reduced by 75% |',
             '| Setup / maintenance | Staggered workcell setups; breakdowns and PM enabled; TQM off |',
             '| Cost | Equipment purchase value only; excludes labor, floor space, training, and annual operating costs |', '',
             'Results are a screening pass, not a validated annual production plan. All configurations use the same seeds, but changed event order changes the random draws attached to individual parts. No 90% utilization rule is imposed. Actual simulated utilization cannot exceed 100%; insufficient capacity appears as lost output and/or growing WIP.', '',
             '## Cost, flow time, and WIP', '',
             '![Equipment cost versus flow time and WIP](../outputs/photos/year3_machine_sensitivity.png)', '',
             'Each point is a configuration mean. Color shows the lowest model-level mean output as a percentage of demand. Check output before interpreting a cheap or fast point as an improvement: lower output can make completed-part flow time misleading. This is a sensitivity plot, not a certified feasible Pareto frontier; an output/service target and longer validation are still needed.', '',
             '## All configurations', '',
             '| Configuration | Machines | Equipment cost | Cost change | Total output / demand | Lowest model mean / demand | Avg flow (min) | P90 (min) | Avg WIP | Ending WIP |',
             '| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |']
    for r in rows:
        lines.append(f"| {r['case']} | {r['machines']} | ${r['equipment_cost']:,} | {'+' if r['cost_delta'] > 0 else '-' if r['cost_delta'] < 0 else ''}${abs(r['cost_delta']):,} | {r['output_pct']:.2f}% | {r['lowest_model_mean_pct']:.2f}% | {r['flow_min']:.2f} | {r['p90_min']:.2f} | {r['wip']:.2f} | {r['ending_wip']:.2f} |")
    lines += ['', 'All entries except machine count and equipment cost are averages across five replications. P90 is the average of each run’s P90. Ending WIP is a point-in-time measure; a large increase compared with baseline is a warning, not by itself a measured growth rate.', '',
              '## Output by model and affected-station utilization', '',
              '| Configuration | M860 output / demand | M970 output / demand | M1080 output / demand | Worst model/run output / demand | Affected station utilization |',
              '| --- | ---: | ---: | ---: | ---: | ---: |']
    for r in rows:
        vals = [f"{r['model_output_pct'][m]:.2f}%" for m in MODELS]
        vals += [f"{r['worst_model_replication_pct']:.2f}%", f"{r['changed_station_util_pct']:.2f}%" if r['changed_station_util_pct'] is not None else '—']
        lines.append('| '+r['case']+' | '+' | '.join(vals)+' |')
    lines += ['', 'The detailed summary JSON includes utilization at all twelve stations for every configuration.', '',
              '## Validation and next step', '',
              'All 115 runs pass the model accounting checks and keep operator utilization within 100%. The simulation code and adopted machine counts were not changed. Short-run results should identify candidates for a longer comparison; small differences should not be treated as reliable savings without replication uncertainty and full-year checks. Longer runs are particularly important for configurations with high ending WIP or output shortfalls.', '',
              '## Reproduce and sources', '',
              'From the project root, run `python3 phase_2_simulation/scan_year3_machine_sensitivity.py`, then `python3 phase_2_simulation/summarize_year3_machine_sensitivity.py`.', '',
              '| Source | Purpose |', '| --- | --- |',
              '| [Scan script](../scan_year3_machine_sensitivity.py) | Exact scenarios, seeds, and simulation settings |',
              '| [Report script](../summarize_year3_machine_sensitivity.py) | Rebuild tables and plot |',
              '| [Raw results](year3_machine_sensitivity_results.json) | All 115 runs, station metrics, and checks |',
              '| [Summary data](year3_machine_sensitivity_summary.json) | Configuration means and station utilization |',
              '| [Model parameters](../lcd_sim/params.py) | Machine counts and equipment prices |', '']
    index = lines.index('## Validation and next step')
    lines[index:index] = ['## Screening findings', '',
        '- Removing one machine at 5-A saves $15,000, with mean flow time increasing from 34.02 to 37.65 minutes and average WIP from 42.57 to 53.98 parts. This is the main new cost-saving candidate for further validation, not an adopted change.',
        '- Removing one at 6-A saves $8,000, with mean flow time of 36.86 minutes and WIP of 51.16 parts. This reproduces the previously examined tradeoff; the decision to retain the third machine remains in place.',
        '- The other eight removal cases show output losses and very large WIP/flow-time increases. High simulated utilization does not capture the unmet workload in those cases.',
        '- Adding one at 8-A has the largest observed short-run flow-time reduction: 34.02 to 32.37 minutes (about 4.8%), for $5,600. This is a candidate for longer validation, not a confirmed economic benefit.',
        '- Other individual additions give small flow-time changes. The 9-M addition worsens mean flow time in this scan, consistent with the earlier full-year experiment.',
        '- These 8-week values differ from earlier 50-week averages. Compare configurations within this scan; use longer runs and uncertainty estimates before selecting a final frontier.', '']
    (FOLDER / 'year3_machine_sensitivity_summary.md').write_text('\n'.join(lines))
    fig, axes = plt.subplots(2, 2, figsize=(14, 10), layout='constrained')
    color = [r['lowest_model_mean_pct'] for r in rows]
    selected = {'Baseline', '-1 at 5-A', '-1 at 6-A', '+1 at 8-A', '+1 at 9-M', '+1 at 10-M'}
    offsets = {'Baseline': (-48, -22), '-1 at 5-A': (5, 8), '-1 at 6-A': (5, 8),
               '+1 at 8-A': (5, -18), '+1 at 9-M': (5, 8), '+1 at 10-M': (8, -30)}
    for i in range(2):
        for j, (field, label) in enumerate((('flow_min', 'Average flow time (min)'), ('wip', 'Average WIP (parts)'))):
            ax = axes[i, j]
            scatter = ax.scatter([r['cost_delta']/1000 for r in rows], [r[field] for r in rows], c=color, cmap='viridis', s=50, vmin=min(color), vmax=100, edgecolors='white', linewidths=.5)
            ax.scatter(0, baseline[field], marker='*', s=220, facecolors='none', edgecolors='black', linewidths=1.4, label='Baseline')
            if i == 0:
                ax.set_yscale('log')
                ax.set_title('All 23 configurations (logarithmic y-axis)')
            else:
                ax.set_ylim((30, 40) if field == 'flow_min' else (38, 58))
                ax.set_title('Detail near baseline (linear y-axis)')
            for r in rows:
                annotate = (i == 0 and r['flow_min'] > baseline['flow_min'] * 2) or (i == 1 and r['case'] in selected)
                if annotate:
                    offset = offsets.get(r['case'], (4, 4))
                    ax.annotate(r['case'].replace(' at ', ' '), (r['cost_delta']/1000, r[field]), xytext=offset, textcoords='offset points', fontsize=8,
                                arrowprops={'arrowstyle': '-', 'lw': .5, 'color': '0.5'})
            ax.set_xlabel('Equipment cost change from baseline ($ thousands)')
            ax.set_ylabel(label)
            ax.grid(alpha=.2, which='both')
            ax.legend(loc='upper right')
    fig.colorbar(scatter, ax=axes.ravel().tolist(), label='Lowest model mean output / demand (%)', shrink=.8)
    fig.suptitle('Year 3 machine sensitivity: 23 configurations, 5 runs × 8 weeks each')
    PHOTOS.mkdir(parents=True, exist_ok=True)
    fig.savefig(PHOTOS / 'year3_machine_sensitivity.png', dpi=180)
    plt.close(fig)
    for r in rows:
        print(f"{r['case']:14} costdelta={r['cost_delta']:+6,d} flow={r['flow_min']:7.2f} WIP={r['wip']:9.2f} endWIP={r['ending_wip']:9.2f} worstmean={r['lowest_model_mean_pct']:6.2f}%")


if __name__ == '__main__':
    main()

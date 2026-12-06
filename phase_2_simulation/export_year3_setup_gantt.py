"""Export an actual-run machine setup timeline; no production rules are changed."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
import pandas as pd

from lcd_sim.model import simulate
from lcd_sim.params import get_scenario
from lcd_sim.stats import collect
from lcd_sim.plots import STATE_COLOR, STATE_LABEL

ROOT = Path(__file__).resolve().parent


def main():
    sc = get_scenario(3, release_mode="heijunka", setup_scope="workcell",
                      scrap_scale=.25, seed=1, warmup_weeks=2, run_weeks=1,
                      keep_logs=True, op_log_weeks=1)
    plant = simulate(sc)
    res = collect(plant)
    assert all(v == 0 for k, v in res.checks.items() if "must be 0" in k), res.checks
    rows = [(ws, m.name, state, start, end)
            for ws, st in plant.stations.items() for m in st.machines
            for state, start, end in m.state_log]
    states = pd.DataFrame(rows, columns=["Station", "Machine", "State", "Start", "End"])
    setups = res.op_log[res.op_log.Task == "setup"].copy()
    setups["Duration_min"] = setups.End - setups.Start
    setups["Start_after_warmup_min"] = setups.Start - sc.warmup_min
    setups["End_after_warmup_min"] = setups.End - sc.warmup_min
    for machine, group in states.groupby("Machine", sort=False):
        assert abs((group.End - group.Start).sum() - sc.run_min) < 1e-6, machine
        assert (group.Start.to_numpy()[1:] >= group.End.to_numpy()[:-1] - 1e-8).all()
    # Every completed logged setup must have the same machine-state interval.
    for row in setups.itertuples():
        match = states[(states.Machine == row.Machine) & (states.State == "Setup")]
        assert ((abs(match.Start - row.Start) < 1e-8) &
                (abs(match.End - row.End) < 1e-8)).any()
        assert abs(row.Duration_min - sc.op_times(row.Model, row.Station)["setup"]) < 1e-8

    station = "5-A"
    local = setups[setups.Station == station].sort_values("Start")
    # Show the first fully observed multi-machine lot setup after warm-up.
    candidates = [(g.Start.min(), lot, g) for lot, g in local.groupby("Lot")
                  if g.Machine.nunique() >= 2 and g.Start.min() > sc.warmup_min + 15]
    _, lot, focus = min(candidates, key=lambda x: x[0])
    z0, z1 = float(focus.Start.min() - 12), float(focus.End.max() + 18)
    machines = [m.name for m in plant.stations[station].machines]
    visible = states[states.Station == station]
    fig, axes = plt.subplots(2, 1, figsize=(14, 8), gridspec_kw={"height_ratios": [1, 1.25]})
    fig.subplots_adjust(top=.80, bottom=.19, left=.10, right=.97, hspace=.64)

    def timeline(ax, start, end, scale):
        for i, machine in enumerate(machines):
            group = visible[(visible.Machine == machine) & (visible.End > start) &
                            (visible.Start < end)]
            for state, intervals in group.groupby("State"):
                bars = [(max(r.Start, start) - start,
                         min(r.End, end) - max(r.Start, start)) for r in intervals.itertuples()]
                ax.broken_barh([(x / scale, width / scale) for x, width in bars],
                               (i - .30, .60), facecolors=STATE_COLOR[state],
                               edgecolors="none", zorder=3 if state == "Setup" else 2)
        ax.set_yticks(range(len(machines)), machines)
        ax.set_ylim(len(machines) - .45, -.65)
        ax.set_xlim(0, (end - start) / scale)
        ax.grid(axis="y", visible=False)

    timeline(axes[0], sc.warmup_min, sc.warmup_min + sc.run_min, 60)
    axes[0].axvspan((z0 - sc.warmup_min) / 60, (z1 - sc.warmup_min) / 60,
                    facecolor="none", edgecolor="#111111", linewidth=1.4, zorder=5)
    axes[0].set_title("Full measured week • outlined window is enlarged below", loc="left")
    axes[0].set_xlabel("Productive hours after the two-week warm-up")
    timeline(axes[1], z0, z1, 1)
    axes[1].set_title(f"Setup detail • {focus.Model.iloc[0]}, lot {lot}", loc="left")
    axes[1].set_xlabel(f"Productive minutes from hour {(z0 - sc.warmup_min) / 60:.2f} after warm-up")
    detail = local[(local.End > z0) & (local.Start < z1)]
    for row in detail.itertuples():
        i = machines.index(row.Machine)
        x = (row.Start + row.End) / 2 - z0
        axes[1].text(x, i - .38, f"{row.Model} · lot {row.Lot}\n{row.Duration_min:.1f} min · {row.Operator}",
                     ha="center", va="bottom", fontsize=7, color="#684400")
    fig.suptitle("Staggered machine setups at station 5-A", x=.10, ha="left",
                 fontsize=19, fontweight="bold", y=.97)
    fig.text(.10, .915, "Actual Year 3 simulation • heijunka releases • 34 machines plantwide • seed 1",
             fontsize=10, color="#52514e")
    fig.legend(handles=[Patch(facecolor=STATE_COLOR[s], label=STATE_LABEL[s])
                        for s in STATE_COLOR], loc="upper left", bbox_to_anchor=(.095, .895),
               ncol=6, frameon=False)
    # Quantify the illustrated overlap rather than assuming another machine stays busy throughout.
    overlap = []
    for r in focus.itertuples():
        other = visible[(visible.Machine != r.Machine) & (visible.State == "Busy")]
        if any(min(b.End, r.End) > max(b.Start, r.Start) for b in other.itertuples()):
            overlap.append(r.Machine)
    fig.text(.10, .095,
             "Gold = setup; blue = processing (including unattended automatic cycles). Each setup uses one operator.\n"
             "A machine prepares once per lot it handles, then resumes; other machines can continue independently.\n"
             "Setup inputs include the 75% reduction; displayed durations also include the model's efficiency adjustment.\n"
             "The timeline uses productive time; overnight and weekend calendar gaps are omitted.",
             fontsize=9, linespacing=1.6, color="#52514e", va="center")
    photos = ROOT / "outputs/photos"
    docs = ROOT / "presentation_documentation"
    photos.mkdir(parents=True, exist_ok=True)
    docs.mkdir(parents=True, exist_ok=True)
    fig.savefig(photos / "year3_setup_gantt.png", dpi=220)
    fig.savefig(photos / "year3_setup_gantt.svg")
    plt.close(fig)
    states.to_csv(docs / "year3_machine_state_timeline.csv", index=False)
    setups.to_csv(docs / "year3_setup_timing.csv", index=False)
    summary = dict(year=3, seed=1, station=station, focus_lot=int(lot),
                   focus_model=focus.Model.iloc[0], setup_staggered=sc.setup_staggered,
                   setup_scope=sc.setup_scope, warmup_weeks=2, measured_weeks=1,
                   zoom_start_after_warmup_min=z0-sc.warmup_min,
                   zoom_end_after_warmup_min=z1-sc.warmup_min,
                   focus_setups_with_other_machine_processing=overlap,
                   focus_setup_count=len(focus), all_station_setup_count=len(setups))
    (docs / "year3_setup_gantt_stats.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()

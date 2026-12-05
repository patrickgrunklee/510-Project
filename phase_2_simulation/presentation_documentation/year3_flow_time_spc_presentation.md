# Year 3 flow-time control charts — presentation version

![Year 3 flow time control charts](../outputs/photos/year3_flow_time_spc_presentation.png)

[High-resolution PNG](../outputs/photos/year3_flow_time_spc_presentation.png) · [Scalable SVG](../outputs/photos/year3_flow_time_spc_presentation.svg)

Current 34-machine plan; heijunka releases; 75% setup reduction; SPC scrap multiplier 0.25; breakdowns and planned maintenance enabled. One replication (seed 1), 2-week warm-up and 8 measured weeks. Flow time includes queues, matching, setup, processing, and downtime, measured in productive minutes.

| Model | Finished displays | Mean (min) | P90 (min) | Lower control limit (min) | Upper control limit (min) |
| --- | ---: | ---: | ---: | ---: | ---: |
| M860 | 10,273 | 25.0 | 37.2 | 22.9 | 27.0 |
| M970 | 8,847 | 35.2 | 47.5 | 32.7 | 37.8 |
| M1080 | 9,833 | 38.6 | 51.1 | 36.3 | 40.9 |

Every observation is retained without smoothing or averaging. All panels use the same linear y-axis. The mean and individuals control limits are unchanged from the detailed chart, converted from hours to minutes. Control limits are estimated from these observations using the moving range; they are not service specifications. Consecutive display times are correlated, so Western Electric rule colors and counts are omitted from the presentation view rather than interpreted as independent defect signals.

The original detailed diagnostic chart and statistics remain in [the heijunka notebook](../heijunka_simulation.ipynb), below the presentation chart. Rebuild the PNG and SVG with `python3 phase_2_simulation/export_year3_flow_time_presentation.py`.

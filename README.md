# Honeybee-Swarm-Kinematics

Analyzing honeybee kinematics and behavior from manual honeybee swarm tracking data (`C005`, `C006`).


## Results

### Moving Bee Mean Speed Over Time
![Strip plot of moving bee mean speed in body lengths per second over recording time for C005](results/c005_moving_speed_over_time.png)
![Strip plot of moving bee mean speed in body lengths per second over recording time for C006](results/c006_moving_speed_over_time.png)

### Proportion of Active Bees Over Time
![Line plot comparing the percentage of active bees over time for both C005 and C006](results/active_proportion_over_time.png)

### Tracking End Outcomes (C006)
![Stacked bar chart of C006 tracking end outcomes showing full clip, submerged, and flew off counts per window](results/c006_stop_types.png)

### Emerging vs. Surface Bee Activity (C006)
![Box plots comparing mean speed and total distance for emerged versus surface-starting bees in C006](results/c006_emerging_vs_surface.png)

## How to run

```bash
python run_pipeline.py
```


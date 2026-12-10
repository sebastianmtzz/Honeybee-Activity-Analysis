"""
Visualize data: mean speed strip plot, 
"""

import matplotlib
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from pathlib import Path

from src.parser import parse_data

PROJECT_ROOT = Path(__file__).resolve().parent.parent
RESULTS_DIR = PROJECT_ROOT / "results"
RESULTS_DIR.mkdir(parents=True, exist_ok=True)


def plot_mean_speed_strip(
    tracksdf: pd.DataFrame,
    filename: str
):
    """
    Plot a strip plot for each video. Horizontal axes contain the time frames. mean and median both plotted.
    """

    moving_df = tracksdf[tracksdf["is_moving"]].copy()#filter out stationary bees
    window_stats = moving_df.groupby("window_min")["mean_speed_bl_s"].agg(["mean", "median"])   
    
    fig, ax = plt.subplots(figsize = (8,4.5))
    plt.scatter(
        x = moving_df["window_min"],
        y = moving_df["mean_speed_bl_s"],
        alpha=0.5,
        label = "Individual bee mean speed"
    )
    ax.plot(window_stats.index, window_stats["median"], color = 'g',marker="D", linewidth=2, label="Window median")
    ax.plot(window_stats.index, window_stats["mean"], color = 'r', marker="s", linestyle="--", linewidth=1.5, label="Window mean")
    ax.set_xlabel("Recording Time (min)")
    ax.set_ylabel("Mean Speed (body lengths/s)")
    ax.set_title(f"Moving Bee Mean Speed Over Time ({moving_df['video'].iloc[0]})")
    ax.legend()
    #save to results
    out_path = RESULTS_DIR / filename
    fig.savefig(out_path, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved: {out_path}")


if __name__ == "__main__":

    points_c5, tracks_c5 = parse_data("data/C005_CompleteTracking.json")
    points_c6, tracks_c6 = parse_data("data/C006_CompleteTracking.json")
    mean_speed_stripplt(tracks_c5)
    mean_speed_stripplt(tracks_c6)
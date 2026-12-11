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

def plot_active_proportion(
    tracks_dict: dict[str, pd.DataFrame],
    filename: str = "active_proportion_over_time.png",
):
    """
    Plot % of moving bees per window for each video.
    """
    fig, ax = plt.subplots(figsize=(8, 4.5))

    for label, tracks_df in tracks_dict.items():
        pct_moving = tracks_df.groupby("window_min")["is_moving"].mean() * 100
        ax.plot(pct_moving.index, pct_moving.values, marker="o", linewidth=2, label=label)

    ax.set_xlabel("Recording Time (min)")
    ax.set_ylabel("Active Bees (%)")
    ax.set_ylim(0, 100)
    ax.set_title("Proportion of Active Bees Over Time")
    ax.legend()

    out_path = RESULTS_DIR / filename
    fig.savefig(out_path, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved: {out_path}")

def plot_stop_types(
    tracks_df: pd.DataFrame,
    filename: str = "c006_stop_types.png",
):
    """
    Stacked bar chart of full_clip vs submerged vs flew_off per window (only for c006)
    """
    counts = tracks_df.groupby(["window_min", "stop_type"]).size().unstack(fill_value=0)
    # make sure theres a consistent column order even if a type has 0 events
    for col in ["full_clip", "submerged", "flew_off"]:
        if col not in counts.columns:
            counts[col] = 0
    counts = counts[["full_clip", "submerged", "flew_off"]]

    fig, ax = plt.subplots(figsize=(8, 4.5))
    counts.plot(kind="bar", stacked=True, ax=ax, color=["#6c8ebf", "#e69f00", "#d55e00"])
    ax.set_xlabel("Recording Time (min)")
    ax.set_ylabel("Number of Bees")
    ax.set_title(f"Tracking End Outcomes per Window ({tracks_df['video'].iloc[0]})")
    ax.legend(["Stayed full 20 seconds", "Submerged (early low speed)", "Flew off (speed spike)"])
    plt.xticks(rotation=0)

    out_path = RESULTS_DIR / filename
    fig.savefig(out_path, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved: {out_path}")

def plot_emerging_vs_surface(
    tracks_df: pd.DataFrame,
    filename: str = "c006_emerging_vs_surface.png",
):
    """
    Compare mean speed and total distance for emerged vs surface-starting bees (only for c006)
    """
    subset = tracks_df[tracks_df["start_type"].isin(["surface", "emerged"])].copy()
    groups = ["surface", "emerged"]
    labels = [
        f"Surface\n(n={(subset['start_type'] == 'surface').sum()})",
        f"Emerged\n(n={(subset['start_type'] == 'emerged').sum()})",
    ]

    fig, axes = plt.subplots(1, 2, figsize=(9, 4.2))
    metrics = [
        ("mean_speed_bl_s", "Mean Speed (BL/s)"),
        ("total_dist_bl", "Total Distance (BL)"),
    ]

    for ax, (col, ylabel) in zip(axes, metrics):
        data = [subset.loc[subset["start_type"] == g, col].dropna() for g in groups]
        ax.boxplot(data, tick_labels=labels, showfliers=False)
        for i, vals in enumerate(data, start=1):
            jitter = np.random.uniform(-0.08, 0.08, size=len(vals))
            ax.scatter(np.full(len(vals), i) + jitter, vals, alpha=0.45, s=18)
        ax.set_ylabel(ylabel)

    fig.suptitle(f"Emerging vs. Surface Bee Activity ({tracks_df['video'].iloc[0]})")
    plt.tight_layout()

    out_path = RESULTS_DIR / filename
    fig.savefig(out_path, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved: {out_path}")

def plot_mean_speed_strip(
    tracksdf: pd.DataFrame,
    filename: str
):
    """
    Plot a strip plot for one video. Horizontal axes contain the time frames. mean and median both plotted.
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
    
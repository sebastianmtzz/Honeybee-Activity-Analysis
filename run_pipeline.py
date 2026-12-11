

from pathlib import Path
from src.parser import parse_data
from src.plots import plot_mean_speed_strip
from src.plots import plot_active_proportion
from src.plots import plot_stop_types
from src.plots import plot_emerging_vs_surface



PROJECT_ROOT = Path(__file__).resolve().parent
DATA_DIR = PROJECT_ROOT / "data"


def main():
    datasets = [
        ("C005","C005_CompleteTracking.json", "c005_moving_speed_over_time.png"),
        ("C006","C006_CompleteTracking.json", "c006_moving_speed_over_time.png"),
    ]

    all_tracks = {}
    for label, data_name, results_name in datasets:
        points_df, tracks_df = parse_data(
            DATA_DIR / data_name,
            video_width=3840,
            video_height=2160,
            body_length_px=99.3,
        )
        all_tracks[label] = tracks_df #all_tracks to store both datasets
        plot_mean_speed_strip(tracks_df, filename=results_name) #plot the mean speed split plot for each video individually

    # active vs stationary bees plot for both videos
    plot_active_proportion(all_tracks)

    # only plot these for C006 due to the consistent tracking methods
    plot_stop_types(all_tracks["C006"])
    plot_emerging_vs_surface(all_tracks["C006"])


if __name__ == "__main__":
    main()
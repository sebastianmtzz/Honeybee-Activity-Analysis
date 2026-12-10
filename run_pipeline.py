

from pathlib import Path
from src.parser import parse_data
from src.plots import plot_mean_speed_strip

PROJECT_ROOT = Path(__file__).resolve().parent
DATA_DIR = PROJECT_ROOT / "data"


def main():
    datasets = [
        ("C005_CompleteTracking.json", "c005_moving_speed_over_time.png"),
        ("C006_CompleteTracking.json", "c006_moving_speed_over_time.png"),
    ]

    for data_name, results_name in datasets:
        points_df, tracks_df = parse_data(
            DATA_DIR / json_name,
            video_width=3840,
            video_height=2160,
            body_length_px=99.3,
        )
        plot_mean_speed_strip(tracks_df, filename=results_name)


if __name__ == "__main__":
    main()
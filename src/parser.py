"""
parse and process raw data
"""
import json
import pandas as pd
import numpy as np


def parse_data(
    path:str, 
    video_width: int = 1920,
    video_height: int = 1080,
    body_length_px: float = 99.3, 
    threshold_bl: float = 1.0,
) -> pd.DataFrame:

    """
    
    """

    with open(path, "r") as f: #open file in read mode as f

        raw = json.load(f) #load data into raw

    #since some tracking is out of order, load and organize
    df = pd.DataFrame(raw["annotations"])
    df = df.sort_values(["trackId","time"]).reset_index(drop=True)

    # convert to pixels
    df["x_px"] = df["x"] * video_width
    df["y_px"] = df["y"] * video_height

    
    df["dx_px"] = df.groupby("trackId")["x_px"].diff() #compute horizontal change 
    df["dy_px"] = df.groupby("trackId")["y_px"].diff() #compute vertical change
    df["dt"] = df.groupby("trackId")["time"].diff() #compute change in time
    df["step_dist_px"] = np.hypot(df["dx_px"], df["dy_px"]) #computes stragline distance moved during step
    df["speed_px_s"] = df["step_dist_px"] / df["dt"] #compute instantaneous speed px/s
    df["speed_bl_s"] = df["speed_px_s"] / body_length_px #copmute body lengths per second

    
    summaries = []
    for tid, g in df.groupby("trackId", sort=False):
        x = g["x_px"].to_numpy()
        y = g["y_px"].to_numpy()
        t = g["time"].to_numpy()

        dist_from_start = np.hypot(x - x[0], y - y[0]) #compute the distance bee is from init pos
        net_disp_px = dist_from_start[-1] #net displacement 
        max_excursion_px = dist_from_start.max() #calculate furthest distance bee moves from start
        total_dist_px = g["step_dist_px"].sum(skipna=True) #compute total distance traveled
        duration_s = t[-1] - t[0] #time tracked

        summaries.append({
            "video": raw.get("videoFileName"),
            "trackId": tid,
            "bee": g["behavior"].iloc[0],
            "window_min": int(round(t[0] / 60.0)),  #minute that bee is tracked in
            "start_time_s": t[0],
            "duration_s": duration_s,
            "n_points": len(g),
            "net_disp_bl": net_disp_px / body_length_px,
            "max_excursion_bl": max_excursion_px / body_length_px,
            "total_dist_bl": total_dist_px / body_length_px,
            "mean_speed_bl_s": g["speed_bl_s"].mean(skipna=True),
            "median_speed_bl_s": g["speed_bl_s"].median(skipna=True),
        })

    tracks_df = pd.DataFrame(summaries) 
    tracks_df["is_moving"] = tracks_df["max_excursion_bl"] >= threshold_bl #determine if stationary

    return df, tracks_df

if __name__ == "__main__":

    points_c5, tracks_c5 = parse_data("data/C005_CompleteTracking.json")

    moving_c5 = tracks_c5[tracks_c5["is_moving"]]
    print(tracks_c5)
    print(f"Moving bees: {len(moving_c5)} / {len(tracks_c5)}")
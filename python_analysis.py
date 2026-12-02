
import pandas as pd
import numpy as np
from pathlib import Path

# ==========================================
# TRANSITPULSE - CHENNAI MTC DATA ANALYSIS
# ==========================================

DATA_PATH = Path(r"C:\Users\sures\Downloads\mtc-bus")

# 1. LOAD DATASETS
print("\n===== LOADING DATASETS =====")

routes = pd.read_csv(
    DATA_PATH / "routes.txt",
    dtype={"route_id": str}
)

trips = pd.read_csv(
    DATA_PATH / "trips.txt",
    dtype={"trip_id": str, "route_id": str}
)

stops = pd.read_csv(
    DATA_PATH / "stops.txt",
    dtype={"stop_id": str}
)

stop_times = pd.read_csv(
    DATA_PATH / "stop_times.txt",
    dtype={"trip_id": str, "stop_id": str}
)

datasets = {
    "Routes": routes,
    "Trips": trips,
    "Stops": stops,
    "Stop Times": stop_times
}

# 2. DATASET OVERVIEW
print("\n===== TRANSITPULSE DATA ANALYSIS =====")

for name, df in datasets.items():
    print(f"\n{name}")
    print("Rows:", df.shape[0])
    print("Columns:", df.shape[1])
    print("Missing Values:", df.isnull().sum().sum())
    print("Duplicate Rows:", df.duplicated().sum())

# 3. MISSING VALUE ANALYSIS
print("\n===== TRIPS MISSING VALUE DETAILS =====")

missing_report = trips.isnull().sum()

print(missing_report[missing_report > 0])

print("\nMissing Percentage:")
print((trips.isnull().mean() * 100).round(2))

missing_report.to_csv(
    DATA_PATH / "trips_missing_values.csv",
    header=["missing_count"]
)

# 4. NUMPY COORDINATE ANALYSIS
latitude = stops["stop_lat"].to_numpy(dtype=float)
longitude = stops["stop_lon"].to_numpy(dtype=float)

valid_coordinates = (
    np.isfinite(latitude)
    & np.isfinite(longitude)
    & (latitude >= -90)
    & (latitude <= 90)
    & (longitude >= -180)
    & (longitude <= 180)
)

print("\n===== NUMPY COORDINATE ANALYSIS =====")
print("Total Stops:", len(stops))
print("Valid Coordinates:", np.sum(valid_coordinates))
print("Invalid Coordinates:", np.sum(~valid_coordinates))

if np.any(valid_coordinates):
    print(
        "Average Latitude:",
        np.mean(latitude[valid_coordinates])
    )
    print(
        "Average Longitude:",
        np.mean(longitude[valid_coordinates])
    )

# 5. ROUTE-WISE TRIP ANALYSIS
route_summary = (
    trips.groupby("route_id")["trip_id"]
    .nunique()
    .reset_index(name="scheduled_trip_count")
)

top_routes = (
    route_summary
    .sort_values(
        by="scheduled_trip_count",
        ascending=False
    )
    .head(10)
)

print("\n===== TOP 10 ROUTES =====")
print(top_routes.to_string(index=False))

# 6. STOP-WISE ACTIVITY ANALYSIS
stop_summary = (
    stop_times.groupby("stop_id")["trip_id"]
    .nunique()
    .reset_index(name="scheduled_visit_count")
)

top_stops = (
    stop_summary
    .sort_values(
        by="scheduled_visit_count",
        ascending=False
    )
    .head(10)
)

print("\n===== TOP 10 BUS STOPS BY ACTIVITY =====")
print(top_stops.to_string(index=False))

# 7. ADD ACTUAL STOP NAMES
top_stops_named = top_stops.merge(
    stops[["stop_id", "stop_name"]],
    on="stop_id",
    how="left"
)

top_stops_named = top_stops_named[
    [
        "stop_id",
        "stop_name",
        "scheduled_visit_count"
    ]
]

print("\n===== TOP 10 BUS STOPS WITH NAMES =====")
print(top_stops_named.to_string(index=False))

# 8. EXPORT ANALYSIS RESULTS
route_summary.to_csv(
    DATA_PATH / "route_analysis.csv",
    index=False
)

stop_summary.to_csv(
    DATA_PATH / "stop_analysis.csv",
    index=False
)

top_routes.to_csv(
    DATA_PATH / "top_10_routes.csv",
    index=False
)

top_stops.to_csv(
    DATA_PATH / "top_10_stops.csv",
    index=False
)

top_stops_named.to_csv(
    DATA_PATH / "top_10_stops_with_names.csv",
    index=False
)

print("\n===== EXPORT COMPLETED =====")
print("1. route_analysis.csv")
print("2. stop_analysis.csv")
print("3. top_10_routes.csv")
print("4. top_10_stops.csv")
print("5. top_10_stops_with_names.csv")
print("6. trips_missing_values.csv")

print("\nTRANSITPULSE PYTHON ANALYSIS COMPLETED SUCCESSFULLY!")

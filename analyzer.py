"""Core functions for validating and summarizing field observations."""

import csv
from statistics import mean

REQUIRED_COLUMNS = {"field_id", "crop", "soil_moisture_pct", "rainfall_mm"}


def load_observations(file_path):
    """Load CSV rows and convert numeric columns to floats."""
    observations = []
    with open(file_path, newline="", encoding="utf-8") as csv_file:
        reader = csv.DictReader(csv_file)
        if not reader.fieldnames or not REQUIRED_COLUMNS.issubset(reader.fieldnames):
            missing = REQUIRED_COLUMNS - set(reader.fieldnames or [])
            raise ValueError(f"Missing required CSV columns: {', '.join(sorted(missing))}")

        for line_number, row in enumerate(reader, start=2):
            try:
                moisture = float(row["soil_moisture_pct"])
                rainfall = float(row["rainfall_mm"])
            except (TypeError, ValueError):
                raise ValueError(f"Invalid numeric value on CSV line {line_number}")

            if not 0 <= moisture <= 100:
                raise ValueError(f"Soil moisture must be between 0 and 100 (line {line_number})")
            if rainfall < 0:
                raise ValueError(f"Rainfall cannot be negative (line {line_number})")

            observations.append({
                "field_id": row["field_id"].strip(),
                "crop": row["crop"].strip(),
                "soil_moisture_pct": moisture,
                "rainfall_mm": rainfall,
            })

    if not observations:
        raise ValueError("The CSV file contains no observations.")
    return observations


def summarize_observations(observations, low_moisture_threshold=25.0):
    """Return basic metrics and field IDs below the moisture threshold."""
    if not observations:
        raise ValueError("At least one observation is required.")
    if not 0 <= low_moisture_threshold <= 100:
        raise ValueError("Threshold must be between 0 and 100.")

    moisture_values = [item["soil_moisture_pct"] for item in observations]
    rainfall_values = [item["rainfall_mm"] for item in observations]
    low_moisture_fields = [
        item["field_id"] for item in observations
        if item["soil_moisture_pct"] < low_moisture_threshold
    ]

    return {
        "observation_count": len(observations),
        "average_soil_moisture_pct": mean(moisture_values),
        "average_rainfall_mm": mean(rainfall_values),
        "low_moisture_fields": low_moisture_fields,
    }

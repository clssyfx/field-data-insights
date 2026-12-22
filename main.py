"""Command-line entry point for Field Data Insights."""

import argparse
from analyzer import load_observations, summarize_observations


def main():
    parser = argparse.ArgumentParser(
        description="Summarize fictional agricultural field observations."
    )
    parser.add_argument(
        "--file", default="data/field_observations.csv",
        help="Path to the input CSV file."
    )
    parser.add_argument(
        "--threshold", type=float, default=25.0,
        help="Flag soil moisture values below this percentage (default: 25)."
    )
    args = parser.parse_args()

    try:
        observations = load_observations(args.file)
        summary = summarize_observations(observations, args.threshold)
    except (OSError, ValueError) as error:
        parser.error(str(error))

    print("\nFIELD DATA SUMMARY")
    print("------------------")
    print(f"Observations analysed: {summary['observation_count']}")
    print(f"Average soil moisture: {summary['average_soil_moisture_pct']:.1f}%")
    print(f"Average rainfall: {summary['average_rainfall_mm']:.1f} mm")
    print(f"Low-moisture threshold: {args.threshold:.1f}%")

    if summary["low_moisture_fields"]:
        print("Fields below threshold: " + ", ".join(summary["low_moisture_fields"]))
    else:
        print("Fields below threshold: None")


if __name__ == "__main__":
    main()

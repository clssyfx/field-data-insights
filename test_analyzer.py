"""Tests for the Field Data Insights project."""

import tempfile
import unittest
from pathlib import Path

from analyzer import load_observations, summarize_observations


class AnalyzerTests(unittest.TestCase):
    def test_load_and_summarize_sample_data(self):
        sample = (
            "field_id,crop,soil_moisture_pct,rainfall_mm\n"
            "F001,Rice,22,12\n"
            "F002,Maize,35,8\n"
        )
        with tempfile.TemporaryDirectory() as temp_dir:
            csv_path = Path(temp_dir) / "sample.csv"
            csv_path.write_text(sample, encoding="utf-8")
            observations = load_observations(csv_path)

        summary = summarize_observations(observations, 25)
        self.assertEqual(summary["observation_count"], 2)
        self.assertEqual(summary["low_moisture_fields"], ["F001"])
        self.assertAlmostEqual(summary["average_soil_moisture_pct"], 28.5)

    def test_rejects_invalid_moisture(self):
        sample = (
            "field_id,crop,soil_moisture_pct,rainfall_mm\n"
            "F001,Rice,120,12\n"
        )
        with tempfile.TemporaryDirectory() as temp_dir:
            csv_path = Path(temp_dir) / "bad.csv"
            csv_path.write_text(sample, encoding="utf-8")
            with self.assertRaises(ValueError):
                load_observations(csv_path)

    def test_rejects_empty_summary(self):
        with self.assertRaises(ValueError):
            summarize_observations([])


if __name__ == "__main__":
    unittest.main()

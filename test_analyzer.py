
"""Unit tests for PyLogWatch.

Author: Yug Patel
Email: yug.dev04@gmail.com
"""

__author__ = "Yug Patel"
__email__ = "yug.dev04@gmail.com"

import unittest
import pandas as pd
import analyzer
import tempfile
import os


class TestPyLogWatch(unittest.TestCase):

    def setUp(self):
        # Save the original data
        self.original_df = analyzer.df

        # Create independent test data
        analyzer.df = pd.DataFrame({
            "Date": pd.to_datetime([
                "26-08-2023",
                "28-09-2023",
                "29-09-2023",
                "01-10-2023",
                "31-10-2023"
            ], format="%d-%m-%Y"),

            "level": [
                "INFO", "ERROR", "INFO", "WARNING", "INFO"
            ],

            "message": [
                "Application started",
                "Database connection failed",
                "User logged in",
                "Low disk space",
                "Application stopped"
            ]
        })

    def tearDown(self):
        # Restore the original data
        analyzer.df = self.original_df

    def test_count_error_logs(self):
        self.assertEqual(analyzer.count_error_logs(), 1)

    def test_count_warning_logs(self):
        self.assertEqual(analyzer.count_warning_logs(), 1)

    def test_count_level(self):
        counts = analyzer.count_level()

        self.assertEqual(counts["INFO"], 3)
        self.assertEqual(counts["ERROR"], 1)
        self.assertEqual(counts["WARNING"], 1)

    def test_filter_error_logs(self):
        result = analyzer.filter_logs_by_level("ERROR")

        self.assertEqual(len(result), 1)
        self.assertTrue((result["level"] == "ERROR").all())

    def test_filter_date_range_returns_three_logs(self):
        result = analyzer.filter_logs_by_date_range(
            "28-09-2023", "01-10-2023"
        )
        self.assertEqual(len(result), 3)

    def test_filter_date_range_returns_empty_for_no_matches(self):
        result = analyzer.filter_logs_by_date_range(
            "01-01-2024", "02-01-2024"
        )
        self.assertTrue(result.empty)

    def test_read_logs(self):
        filename = None

        try:
            with tempfile.NamedTemporaryFile(
                mode="w",
                encoding="utf-8",
                suffix=".txt",
                delete=False
            ) as file:
                file.write("INFO Server started\n")
                file.write("ERROR Database failed\n")
                filename = file.name

            result = analyzer.read_logs(filename)

            self.assertEqual(len(result), 2)
            self.assertTrue(result[0].startswith("INFO"))
            self.assertTrue(result[1].startswith("ERROR"))

        finally:
            if filename and os.path.exists(filename):
                os.remove(filename)
    def test_read_logs_missing_file(self):
        result = analyzer.read_logs("missing_file.txt")
        self.assertEqual(result, [])
    
    def test_read_logs_empty_file(self):
        filename = None

        try:
                with tempfile.NamedTemporaryFile(
                mode="w",
                encoding="utf-8",
                suffix=".txt",
                delete=False
                ) as file:
                 filename = file.name

                result = analyzer.read_logs(filename)

                self.assertEqual(result, [])

        finally:
            if filename and os.path.exists(filename):
                os.remove(filename)
        
    def test_filter_invalid_log_level(self):
        result = analyzer.filter_logs_by_level("CRITICAL")
        self.assertTrue(result.empty)
    
    def test_generate_report(self):
        report = analyzer.generate_report()

        self.assertEqual(report["total_logs"], 5)
        self.assertEqual(report["INFO"], 3)
        self.assertEqual(report["WARNING"], 1)
        self.assertEqual(report["ERROR"], 1)
    def test_generate_report_missing_log_levels(self):
        original_df = analyzer.df

        try:
            analyzer.df = pd.DataFrame({
            "Date": pd.to_datetime([
                "01-10-2023",
                "02-10-2023"
            ], format="%d-%m-%Y"),
            "level": ["INFO", "INFO"],
            "message": [
                "Application started",
                "User logged in"
                ]
                })

            report = analyzer.generate_report()

            self.assertEqual(report["total_logs"], 2)
            self.assertEqual(report["INFO"], 2)
            self.assertEqual(report["WARNING"], 0)
            self.assertEqual(report["ERROR"], 0)

        finally:
            analyzer.df = original_df

    def test_generate_report_empty_dataset(self):
        original_df = analyzer.df

        try:
            analyzer.df = pd.DataFrame({
            "Date": pd.to_datetime([]),
            "level": [],
            "message": []
            })

            report = analyzer.generate_report()

            self.assertEqual(report["total_logs"], 0)
            self.assertEqual(report["INFO"], 0)
            self.assertEqual(report["WARNING"], 0)
            self.assertEqual(report["ERROR"], 0)

        finally:
            analyzer.df = original_df
if __name__ == "__main__":
    unittest.main()

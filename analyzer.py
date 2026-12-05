"""Core log analysis functions for PyLogWatch.

Author: Yug Patel
Email: yug.dev04@gmail.com
"""

__author__ = "Yug Patel"
__email__ = "yug.dev04@gmail.com"

import pandas as pd
# Load the CSV file
df = pd.read_csv("sample.csv")

# Convert the Date column into real dates
df["Date"] = pd.to_datetime(df["Date"], format="%d-%m-%Y")

def log_status():
    for row in df.itertuples():
        print(f"Date: {row.Date}, Level: {row.level}, Message: {row.message}") 
def count_level():
    level_counts = df['level'].value_counts()
    return level_counts
def filter_logs_by_level(level):
    level = level.strip().upper()
    available_levels = df["level"].unique()

    if level not in available_levels:
        print(f"Log level '{level}' was not found.")
        return df.iloc[0:0]

    return df[df["level"] == level]
def count_error_logs():
    error_count = df[df['level'] == 'ERROR'].shape[0]
    return error_count
def count_warning_logs():
    warning_count = df[df['level'] == 'WARNING'].shape[0]
    return warning_count

def filter_logs_by_date_range(start_date, end_date):
    start_date = pd.to_datetime(start_date, format="%d-%m-%Y")
    end_date = pd.to_datetime(end_date, format="%d-%m-%Y")

    filtered_logs = df[
        (df["Date"] >= start_date) &
        (df["Date"] <= end_date)
    ]
    return filtered_logs
def export_logs(filtered_logs):
    filtered_logs.to_csv("filtered_logs.csv", index=False)


def read_logs(filename="cloud_logs.txt"):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            return file.readlines()

    except FileNotFoundError:
        return []

     
def generate_report():
    level_counts = count_level()

    report = {
        "total_logs": len(df),
        "INFO": int(level_counts.get("INFO", 0)),
        "WARNING": int(level_counts.get("WARNING", 0)),
        "ERROR": int(level_counts.get("ERROR", 0))
    }

    return report

if __name__ == "__main__":
    print(count_error_logs())
    print(count_warning_logs())
    filtered_logs = filter_logs_by_date_range("28-09-2023", "01-10-2023")
    print(filtered_logs)
    filtered_logs = filter_logs_by_level("ERROR")
    print(filtered_logs)
    print(filter_logs_by_level("WARNING"))
    print(filter_logs_by_level("CRITICAL"))
    export_logs(filtered_logs)  
    read_logs()
    generate_report()

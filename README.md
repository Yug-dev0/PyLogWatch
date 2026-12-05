# PyLogWatch

[![Python](https://img.shields.io/badge/Python-3.10%2B%20(Tested%203.13.2)-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Pandas](https://img.shields.io/badge/Powered%20By-Pandas-150458?logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![Tests](https://img.shields.io/badge/Unit%20Tests-13%2F13%20Passing-2EA44F)](#testing--verification)
[![Interface](https://img.shields.io/badge/Interface-Interactive%20CLI-4B5563)](#cli-menu-reference)
[![Author](https://img.shields.io/badge/Author-Yug%20Patel-blue)](#author)

**PyLogWatch** is a Python- and Pandas-powered command-line log analysis tool for inspecting application logs, counting severity levels, filtering entries by level or date range, exporting filtered subsets to CSV, and generating structured summary reports.

---

## Table of Contents

- [Features](#features)
- [System Architecture & Diagrams](#system-architecture--diagrams)
- [Log Distribution & Analytics Visuals](#log-distribution--analytics-visuals)
- [Project Structure](#project-structure)
- [Quick Start](#quick-start)
- [CLI Menu Reference & Sample Run](#cli-menu-reference--sample-run)
- [Module & API Reference (`analyzer.py`)](#module--api-reference-analyzerpy)
- [Engineering & Paper Notes](#engineering--paper-notes)
- [Testing & Verification](#testing--verification)
- [Known Quirks & Roadmap](#known-quirks--roadmap)
- [Author](#author)

---

## Features

| Capability | Description | Backing Function |
| :--- | :--- | :--- |
| **Inspect Logs** | Prints every log entry with parsed timestamp, level, and message | `analyzer.log_status()` |
| **Level Breakdown** | Aggregates entry counts across all log levels | `analyzer.count_level()` |
| **Targeted Counts** | Computes total `ERROR` and `WARNING` occurrences | `analyzer.count_error_logs()`, `analyzer.count_warning_logs()` |
| **Level Filtering** | Case-insensitive filtering with invalid-level protection | `analyzer.filter_logs_by_level(level)` |
| **Date-Range Filtering** | Inclusive filtering using `DD-MM-YYYY` bounds and validation | `analyzer.filter_logs_by_date_range(start_date, end_date)` |
| **CSV Export** | Exports filtered DataFrames to `filtered_logs.csv` without row indices | `analyzer.export_logs(filtered_logs)` |
| **Summary Report** | Builds a structured dictionary (`total_logs`, `INFO`, `WARNING`, `ERROR`) | `analyzer.generate_report()` |
| **Plain-Text Reader** | Reads text log files safely, returning `[]` on missing files | `analyzer.read_logs(filename)` |
| **Automated Test Suite** | 13 isolated `unittest` cases covering edge cases and empty datasets | `test_analyzer.TestPyLogWatch` |

---

## System Architecture & Diagrams

### 1. High-Level Architecture & Data Flow

```mermaid
flowchart TD
    CSV["sample.csv (Date, level, message)"] -->|"pd.read_csv() + pd.to_datetime()"| DF["In-Memory Pandas DataFrame (analyzer.df)"]
    LOG["cloud.log (Plain-text sample)"] -.->|"read_logs(filename)"| TXT["List of log lines"]

    CLI["main.py (Interactive CLI Menu 1-9)"] -->|"User selection"| DISP{"Menu Dispatcher"}

    DISP -->|"1: View"| F1["log_status()"]
    DISP -->|"2-4: Count"| F2["count_level() / count_error_logs() / count_warning_logs()"]
    DISP -->|"5: Filter Level"| F3["filter_logs_by_level()"]
    DISP -->|"6: Filter Dates"| F4["filter_logs_by_date_range()"]
    DISP -->|"7: Export"| F5["export_logs()"]
    DISP -->|"8: Report"| F6["generate_report()"]

    DF --> F1 & F2 & F3 & F4 & F6
    F3 --> F5 --> OUT["filtered_logs.csv"]
    F1 & F2 & F3 & F4 & F6 --> TERM["Terminal Output"]
    TESTS["test_analyzer.py (TestPyLogWatch - 13 tests)"] -->|"Swaps analyzer.df in setUp/tearDown"| DF
```

### 2. Interactive Request & Validation Sequence

```mermaid
sequenceDiagram
    actor User
    participant CLI as main.py
    participant Core as analyzer.py
    participant Disk as CSV Storage

    Note over Core,Disk: On import, analyzer loads sample.csv and parses Date (%d-%m-%Y)
    User->>CLI: Select Option 6 (Filter by date range)
    CLI->>User: Prompt start_date & end_date (DD-MM-YYYY)
    User-->>CLI: "28-09-2023", "01-10-2023"
    CLI->>Core: Validate format via pd.to_datetime()
    alt Invalid format
        CLI-->>User: "Invalid date! Please use DD-MM-YYYY format."
    else start > end
        CLI-->>User: "Error: Start date cannot be after end date."
    else Valid chronological range
        CLI->>Core: filter_logs_by_date_range(start_date, end_date)
        Core-->>CLI: Filtered DataFrame
        CLI-->>User: Print matching rows (or empty message)
    end

    User->>CLI: Select Option 7 (Export filtered logs)
    CLI->>Core: filter_logs_by_level(level)
    Core-->>CLI: Matching rows
    CLI->>Core: export_logs(filtered_logs)
    Core->>Disk: Write filtered_logs.csv (index=False)
    CLI-->>User: "Export completed!"
```

---

## Log Distribution & Analytics Visuals

Based on the included dataset in [`sample.csv`](sample.csv) (5 entries spanning `26-08-2023` to `31-10-2023`):

### Severity Distribution (Mermaid Chart)

```mermaid
xychart-beta
    title "Log Count by Severity Level (sample.csv)"
    x-axis ["INFO", "WARNING", "ERROR"]
    y-axis "Entry Count" 0 --> 4
    bar [3, 1, 1]
```

### Timeline & Share Breakdown

```text
Severity Distribution (Total: 5 logs)
──────────────────────────────────────────────────────────
INFO     (60%) │ ████████████████████████████████████  3
WARNING  (20%) │ ████████████                          1
ERROR    (20%) │ ████████████                          1
──────────────────────────────────────────────────────────

Chronological Event Timeline (sample.csv)
26-08-2023  [INFO]     Application started
28-09-2023  [ERROR]    Failed to connect to database
29-09-2023  [INFO]     User logged in
01-10-2023  [WARNING]  Low disk space
31-10-2023  [INFO]     Application stopped
```

---

## Project Structure

```text
PyLogWatch/
├── main.py             # Interactive CLI entry point & menu loop
├── analyzer.py         # Core Pandas log analysis, filtering, export & reporting
├── test_analyzer.py    # 13 unittest cases (TestPyLogWatch)
├── sample.csv          # Structured sample dataset (Date, level, message)
├── cloud.log           # Plain-text sample log file
├── filtered_logs.csv   # Exported CSV output generated by Option 7
└── README.md           # Documentation, architecture diagrams & engineering notes
```

---

## Quick Start

### Prerequisites

- **Python 3.10+** (verified on **Python 3.13.2**)
- **Pandas**

### Installation

```bash
python3 -m pip install pandas
```

### Running PyLogWatch

1. **Interactive CLI application:**
   ```bash
   python3 main.py
   ```
2. **Standalone core module demo:**
   ```bash
   python3 analyzer.py
   ```
3. **Unit test suite:**
   ```bash
   python3 -m unittest -v
   ```

### Input CSV Schema (`sample.csv`)

Columns required: `Date,level,message` with dates formatted strictly as `DD-MM-YYYY`.

```csv
Date,level,message
26-08-2023,INFO,Application started
28-09-2023,ERROR,Failed to connect to database
29-09-2023,INFO,User logged in
01-10-2023,WARNING,Low disk space
31-10-2023,INFO,Application stopped
```

---

## CLI Menu Reference & Sample Run

```text
=== PyLogWatch ===
By Yug Patel <yug.dev04@gmail.com>

--- Menu ---
1. Show all log entries
2. Count logs by level
3. Count ERROR logs
4. Count WARNING logs
5. Filter logs by level
6. Filter logs by date range
7. Export filtered logs
8.Report Summary
9. Exit
```

<details>
<summary><strong>Click to expand verified CLI session output</strong></summary>

```text
Enter your choice (1-8): 6
Enter start date (DD-MM-YYYY): 28-09-2023
Enter end date (DD-MM-YYYY): 01-10-2023
        Date    level                        message
1 2023-09-28    ERROR  Failed to connect to database
2 2023-09-29     INFO                 User logged in
3 2023-10-01  WARNING                 Low disk space

Enter your choice (1-8): 8

=== PyLogWatch Summary Report ===
Total logs: 5
INFO logs: 3
WARNING logs: 1
ERROR logs: 1

Enter your choice (1-8): 9
Exiting PyLogWatch.
```

</details>

---

## Module & API Reference (`analyzer.py`)

| Function | Parameters | Return Value | Complexity | Notes |
| :--- | :--- | :--- | :--- | :--- |
| `log_status()` | None | `None` (prints to stdout) | $O(N)$ | Iterates `df.itertuples()` |
| `count_level()` | None | `pd.Series` | $O(N)$ | Uses `df['level'].value_counts()` |
| `count_error_logs()` | None | `int` | $O(N)$ | Counts rows where `level == 'ERROR'` |
| `count_warning_logs()` | None | `int` | $O(N)$ | Counts rows where `level == 'WARNING'` |
| `filter_logs_by_level(level)` | `level: str` | `pd.DataFrame` | $O(N)$ | Normalizes with `.strip().upper()`; returns empty slice `df.iloc[0:0]` if absent |
| `filter_logs_by_date_range(start_date, end_date)` | `str` (`DD-MM-YYYY`) | `pd.DataFrame` | $O(N)$ | Inclusive range filter on parsed `datetime64` column |
| `export_logs(filtered_logs)` | `filtered_logs: pd.DataFrame` | `None` | $O(K)$ | Writes `filtered_logs.csv` with `index=False` ($K$ filtered rows) |
| `read_logs(filename="cloud_logs.txt")` | `filename: str` | `list[str]` | $O(L)$ | Returns `[]` cleanly when `FileNotFoundError` occurs |
| `generate_report()` | None | `dict[str, int]` | $O(N)$ | Keys: `total_logs`, `INFO`, `WARNING`, `ERROR` |

---

## Engineering & Paper Notes

These technical notes document the design decisions, invariants, and trade-offs implemented in **PyLogWatch**:

### Note 1 — Early Temporal Normalization vs. Lexicographic String Comparison
- **Problem:** Dates in `sample.csv` follow `DD-MM-YYYY` (`26-08-2023`). Comparing them as raw strings breaks chronological ordering (`"31-08-2023" > "01-10-2023"` lexicographically, even though August precedes October).
- **Solution:** `analyzer.py` converts `df["Date"]` at load time via `pd.to_datetime(df["Date"], format="%d-%m-%Y")`, and `filter_logs_by_date_range()` converts query bounds with the same explicit format string.
- **Invariant:** Every row comparison `(df["Date"] >= start_date) & (df["Date"] <= end_date)` operates strictly on `datetime64[ns]` values, preventing locale ambiguity between `DD-MM-YYYY` and `MM-DD-YYYY`.

### Note 2 — Defensive Input & Boundary Handling
- **Level Normalization:** `filter_logs_by_level()` applies `level.strip().upper()` and checks membership against `df["level"].unique()` before slicing, returning a schema-preserving empty DataFrame (`df.iloc[0:0]`) instead of raising a `KeyError` or returning an untyped `None`.
- **Two-Stage Date Guard (`main.py` Option 6):** Input strings are parsed inside a `try ... except ValueError` block before validating `start <= end`, separating format errors (`Invalid date! Please use DD-MM-YYYY format.`) from logical domain errors (`Error: Start date cannot be after end date.`).
- **Missing File Resilience:** `read_logs()` isolates `FileNotFoundError` and returns `[]`, ensuring callers can treat missing or empty text logs uniformly.
- **Zero-Default Reporting:** `generate_report()` converts Pandas series values via `int(level_counts.get(..., 0))`, guaranteeing native Python `int` types even when a severity level has zero occurrences or the dataset is empty.

### Note 3 — Deterministic Unit Testing Without Disk Coupling
- **State Isolation:** Because `analyzer.py` loads `sample.csv` into a module-level `df` on import, `TestPyLogWatch` preserves `self.original_df` in `setUp()`, injects a controlled 5-row DataFrame per test, and restores `analyzer.df` in `tearDown()` (and `try/finally` blocks for custom overrides).
- **Ephemeral File I/O:** File-reading tests (`test_read_logs`, `test_read_logs_empty_file`) create OS-level temporary files via `tempfile.NamedTemporaryFile(..., delete=False)` and clean them up unconditionally in `finally` blocks, preventing workspace pollution.

---

## Testing & Verification

Run the complete test suite:

```bash
python3 -m unittest -v
```

**Latest Verified Run:** `Ran 13 tests in 0.018s — OK` (Python 3.13.2)

| Test Case | Target Behavior Verified |
| :--- | :--- |
| `test_count_error_logs` | Exact count of `ERROR` rows (`1`) |
| `test_count_warning_logs` | Exact count of `WARNING` rows (`1`) |
| `test_count_level` | Aggregated counts across `INFO` (`3`), `ERROR` (`1`), `WARNING` (`1`) |
| `test_filter_error_logs` | Level filter returns only `ERROR` rows |
| `test_filter_invalid_log_level` | Unrecognized level (`CRITICAL`) returns an empty DataFrame |
| `test_filter_date_range_returns_three_logs` | Inclusive date range `28-09-2023` to `01-10-2023` returns `3` rows |
| `test_filter_date_range_returns_empty_for_no_matches` | Non-matching future range returns an empty DataFrame |
| `test_read_logs` | Reads non-empty temporary text log lines accurately |
| `test_read_logs_empty_file` | Empty text file returns `[]` |
| `test_read_logs_missing_file` | Non-existent file path returns `[]` cleanly |
| `test_generate_report` | Summary report matches expected totals for standard dataset |
| `test_generate_report_missing_log_levels` | Missing `WARNING`/`ERROR` entries default safely to `0` |
| `test_generate_report_empty_dataset` | Empty DataFrame returns `0` for all report counters |

---

## Known Quirks & Roadmap

### Current Known Quirks
- `main.py` prompts `Enter your choice (1-8):` (and prints `from 1 to 8` on invalid choices) even though **Exit** is option `9`.
- `analyzer.read_logs()` defaults to `"cloud_logs.txt"`, while the included plain-text sample file is `cloud.log` (and `read_logs()` is not yet wired into a CLI menu option).
- `analyzer.py` loads `sample.csv` eagerly at module import time rather than accepting a configurable file path via CLI arguments.

### Planned Improvements
- Fix the `1-9` CLI prompt text and menu formatting spacing (`8. Report Summary`).
- Support custom CSV/log file paths via CLI flags (`argparse`) and add a menu option for `read_logs()`.
- Extend `generate_report()` to support arbitrary log levels (`DEBUG`, `CRITICAL`) and date-scoped summaries.
- Add a `.gitignore` and `requirements.txt`, plus an optional web dashboard/API layer (e.g., FastAPI) on top of `analyzer.py`.

---

## Author

**Yug Patel**  
Email: [yug.dev04@gmail.com](mailto:yug.dev04@gmail.com)

---

**Project:** PyLogWatch  
**Author:** Yug Patel (<yug.dev04@gmail.com>)  
**Language:** Python  
**Status:** Version 1.0 — core CLI, Pandas analytics, unit tests (13/13 passing), and documentation complete.

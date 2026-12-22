# Field Data Insights (Python)

A beginner-friendly Python project that validates and summarizes sample agricultural field observations.

## Why this project?
Satyukt Analytics works with satellite-derived information and data analytics for agriculture. This project is a small learning exercise inspired by that domain. It does **not** use satellite imagery, real farm records, or Satyukt data.

## Features
- Reads field observations from a CSV file.
- Validates required columns and numeric values.
- Calculates average soil moisture and rainfall.
- Flags records with low soil moisture using a configurable threshold.
- Prints a readable summary in the terminal.
- Includes unit tests using Python's built-in `unittest`.

## Tech
- Python 3.10+
- CSV module and standard library only (no third-party packages)

## Run it

```bash
python main.py
```

Use a different CSV file or threshold:

```bash
python main.py --file data/field_observations.csv --threshold 20
```

Run tests:

```bash
python -m unittest discover -s tests -v
```

## Sample data
`data/field_observations.csv` contains fictional sample observations created only for this project. Values are illustrative and should not be used for agricultural decisions.

## Project structure

```text
field-data-insights/
├── data/
│   └── field_observations.csv
├── tests/
│   └── test_analyzer.py
├── analyzer.py
├── main.py
└── README.md
```

## What I learned
- Reading structured data from CSV files
- Functions, loops, conditionals, and exception handling
- Basic input validation
- Separating program logic from the command-line interface
- Writing simple unit tests

## Future improvements
- Store observations in SQLite.
- Expose summaries through a REST API using FastAPI.
- Add charts and richer data validation.
- Work with a properly sourced, documented public agricultural dataset.

## Important
This is an independent educational project. It is not affiliated with or endorsed by Satyukt Analytics.

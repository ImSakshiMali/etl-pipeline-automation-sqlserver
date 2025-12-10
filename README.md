# Automated ETL Pipeline (TXT/CSV/Excel → SQL Server)

This repository contains a ready-made, configurable ETL pipeline written in Python to ingest, clean, validate, and load data files (CSV, TXT, Excel) into a Microsoft SQL Server database.

## Features
- Auto-detects CSV, TXT, XLSX files in the `data/incoming/` folder
- Cleans and standardizes column names and types
- Loads data into staging tables, then merges into target tables
- Simple row-level validation and audit logging
- Configurable via `config.yaml`
- Designed to be CI/CD & scheduler friendly (SQL Agent, cron, or Airflow)

## Structure
```
etl_pipeline_project/
├─ data/
│  ├─ incoming/            # put files here (csv, txt, xlsx)
│  └─ processed/           # pipeline moves processed files here
├─ etl.py                  # main entrypoint
├─ db.py                   # database helper functions
├─ utils.py                # helper utilities (cleaning, validation)
├─ config.yaml             # configuration (DB connection, mappings)
├─ requirements.txt
├─ README.md
└─ .gitignore
```

## Quickstart

1. Create a Python virtual environment and install dependencies:
```bash
python -m venv venv
source venv/bin/activate   # on Windows: venv\Scripts\activate
pip install -r requirements.txt
```

2. Update `config.yaml` with your SQL Server connection string and table mapping.

3. Place your data files (CSV/TXT/XLSX) in `data/incoming/`.

4. Run:
```bash
python etl.py
```

Files will be validated, loaded into the staging schema, and moved to `data/processed/`.

## Notes
- The project uses SQLAlchemy + pyodbc for database connectivity. If you prefer native `pyodbc` or `pymssql`, you can adjust `db.py`.
- For production, add secrets management (Azure KeyVault, AWS Secrets Manager) rather than storing credentials in `config.yaml`.

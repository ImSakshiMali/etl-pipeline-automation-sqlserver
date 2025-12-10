import os
import shutil
import glob
import logging
import yaml
from pathlib import Path
from utils import read_file_to_df, simple_clean, ensure_folder
from db import get_engine, df_to_sql
import datetime

# Setup logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")

BASE = Path(__file__).parent
with open(BASE / "config.yaml", "r") as f:
    cfg = yaml.safe_load(f)

INCOMING = BASE / cfg["paths"]["incoming"]
PROCESSED = BASE / cfg["paths"]["processed"]
ensure_folder(INCOMING)
ensure_folder(PROCESSED)

def process_file(filepath, engine, staging_table_prefix="stg_"):
    logging.info(f"Processing {filepath}")
    df = read_file_to_df(filepath)
    df = simple_clean(df)
    # Add audit columns
    df["_source_file"] = filepath.name
    df["_ingested_at"] = datetime.datetime.utcnow()
    # Use filename (without extension) as table name
    table_name = staging_table_prefix + filepath.stem.lower().replace(" ", "_")
    # Create or append to staging table
    df_to_sql(df, table_name, engine, schema=cfg["database"].get("staging_schema","staging"), if_exists="append", index=False, chunksize=cfg["etl"].get("batch_size",1000))
    logging.info(f"Loaded {len(df)} rows into {table_name}")
    # Move processed file
    dest = PROCESSED / filepath.name
    shutil.move(str(filepath), str(dest))
    logging.info(f"Moved {filepath} -> {dest}")

def main():
    engine = get_engine(cfg["database"])
    files = list(INCOMING.glob("*.*"))
    if not files:
        logging.info("No files to process in incoming folder.")
        return
    for f in files:
        try:
            process_file(f, engine)
        except Exception as e:
            logging.exception(f"Failed processing {f}: {e}")

if __name__ == "__main__":
    main()

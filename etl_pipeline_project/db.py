import urllib
from sqlalchemy import create_engine, text
import pandas as pd

def build_connection_string(cfg):
    driver = cfg.get("driver")
    server = cfg.get("server")
    database = cfg.get("database")
    user = cfg.get("username")
    password = cfg.get("password")
    trusted = cfg.get("trusted_connection", False)
    if trusted:
        params = urllib.parse.quote_plus(f"DRIVER={driver};SERVER={server};DATABASE={database};Trusted_Connection=yes;")
    else:
        params = urllib.parse.quote_plus(f"DRIVER={driver};SERVER={server};DATABASE={database};UID={user};PWD={password}")
    return f"mssql+pyodbc:///?odbc_connect={params}"

def get_engine(cfg):
    conn_str = build_connection_string(cfg)
    engine = create_engine(conn_str, fast_executemany=True)
    return engine

def df_to_sql(df, table_name, engine, schema='dbo', if_exists='append', index=False, chunksize=1000):
    """Writes pandas DataFrame to SQL table using SQLAlchemy. Create table if not exists."""
    # Pandas' to_sql uses SQLAlchemy; for SQL Server, fast_executemany support helps speed.
    df.to_sql(name=table_name, con=engine, schema=schema, if_exists=if_exists, index=index, chunksize=chunksize, method=None)

def execute_sql(engine, sql):
    with engine.connect() as conn:
        conn.execute(text(sql))

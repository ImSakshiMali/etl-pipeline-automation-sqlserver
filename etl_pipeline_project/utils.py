import os
import re
import pandas as pd

def normalize_column_names(cols):
    """Make column names consistent: lowercase, underscores, remove special chars"""
    new_cols = []
    for c in cols:
        c = c.strip()
        c = c.replace(" ", "_")
        c = re.sub(r"[^0-9a-zA-Z_]", "", c)
        c = re.sub(r"_+", "_", c)
        c = c.lower()
        new_cols.append(c)
    return new_cols

def read_file_to_df(filepath):
    """Read CSV, TXT (delimited), or Excel into pandas DataFrame"""
    filepath = str(filepath)
    if filepath.endswith(".csv"):
        df = pd.read_csv(filepath)
    elif filepath.endswith(".txt"):
        # Try to infer delimiter: tab or pipe or comma
        with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
            header = f.readline()
        if "\t" in header:
            df = pd.read_csv(filepath, sep="\t")
        elif "|" in header:
            df = pd.read_csv(filepath, sep="|")
        else:
            df = pd.read_csv(filepath)
    elif filepath.endswith(".xlsx") or filepath.endswith(".xls"):
        df = pd.read_excel(filepath)
    else:
        raise ValueError("Unsupported file type: " + filepath)
    # normalize column names
    df.columns = normalize_column_names(df.columns)
    return df

def simple_clean(df):
    """Basic cleaning: strip strings, convert empty strings to NaN"""
    for col in df.select_dtypes(include=["object"]).columns:
        df[col] = df[col].astype(str).str.strip()
        df[col] = df[col].replace({"": None, "nan": None})
    return df

def ensure_folder(path):
    os.makedirs(path, exist_ok=True)

# Optional imports: prefer pandas/numpy if available, otherwise use stdlib fallbacks
from pathlib import Path
import csv
import math
try:
    import yaml
except Exception:
    yaml = None

try:
    import pandas as pd
except Exception:
    pd = None

try:
    import numpy as np
except Exception:
    np = None


def load_csv(path: str):
    """Load CSV using pandas when available, otherwise using csv.DictReader.
    Returns either a pandas.DataFrame (if pandas is available) or a list of dicts.
    """
    file = Path(path)
    if not file.exists():
        raise FileNotFoundError(f"CSV file not found: {path}")
    if pd is not None:
        df = pd.read_csv(path)
        if df.empty:
            raise ValueError("CSV cannot be empty")
        return df
    # fallback to stdlib csv
    rows = []
    with open(path, newline='', encoding='utf-8') as fh:
        reader = csv.DictReader(fh)
        for r in reader:
            rows.append(r)
    if not rows:
        raise ValueError("CSV cannot be empty")
    return rows


def load_config(path: str) -> dict:
    """Load config file. Prefer YAML if PyYAML is installed, otherwise parse JSON."""
    file = Path(path)
    if not file.exists():
        raise FileNotFoundError(f"Config file not found: {path}")
    with open(path, "r", encoding="utf-8") as f:
        if yaml is not None:
            return yaml.safe_load(f)
        import json
        return json.load(f)


def normalize_column(df, col: str):
    """Normalize a column. Supports pandas.DataFrame or list-of-dicts fallback.

    Returns a list of normalized floats.
    """
    # pandas DataFrame path
    if pd is not None and hasattr(df, 'columns'):
        if col not in df.columns:
            raise KeyError(f"Column {col} not found in DataFrame.")
        x = df[col].to_numpy().astype(float)
        if np is not None:
            return ((x - np.mean(x)) / np.std(x)).tolist()
        # fallback compute using Python
        mean = float(x.mean()) if hasattr(x, 'mean') else float(sum(x) / len(x))
        std = float(x.std()) if hasattr(x, 'std') else (sum((float(v)-mean)**2 for v in x)/len(x))**0.5
        return [ (float(v)-mean)/std for v in x ]

    # fallback path: list of dicts or list of values
    if isinstance(df, list):
        # list of dicts [{col: val}, ...]
        try:
            vals = [float(r[col]) for r in df]
        except Exception:
            # maybe df is a list of numbers
            vals = [float(v) for v in df]
        n = len(vals)
        if n == 0:
            raise ValueError('Empty data')
        mean = sum(vals)/n
        # population std to match numpy default ddof=0
        var = sum((v-mean)**2 for v in vals)/n
        std = math.sqrt(var)
        if std == 0:
            return [0.0 for _ in vals]
        return [ (v-mean)/std for v in vals ]

    raise TypeError('Unsupported data type for normalize_column')

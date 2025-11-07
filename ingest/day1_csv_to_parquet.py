import sys, uuid, time, json 
from pathlib import Path 
import pandas as pd 
import pytest 
import logs

#configuration for raw ,bronze, and logs directores 

BRONZE_ROOT = Path("data/bronze/orders")
RAW_ROOT = Path("data/raw") 
LOG_DIR = Path("logs")

REQUIRED_COLS = [
    "order_id", "customer_id", "order_ts", 
    "status", "subtotal", "tax", "total", "currency", "run_date"
]

#helper functions 

""""Add one JSON line to log/<run_id>.log"""

def log_json(event: str, **fields):
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    record = {
        "ts": time.strftime("%Y-%m-%dT%H:%M:%S"), 
        "run_id": fields.pop("run_id", str(uuid.uuid4())), 
        "event": event, 
        **fields,
    }
    line = json.dumps(record)
    log_path= LOG_DIR / f"{record['run_id']}.log"

    with open(log_path, "a", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)
    return record["run_id"] 

def safe_delete_contents(path:Path): 
    if not path.exists(): 
        return
    for file in path.iterdir(): 
        if file.is_file(): 
            file.unlink()

def atomic_move(src:Path, dst: Path): 
    src.replace(dst)


def clean_orders(df: pd.DataFrame, run_date: str) -> pd.DataFrame: 

    """ Typecast, clean, and drop invalid rows"""
    missing = set(REQUIRED_COLS) - set(df.columns)

    if missing: 
        raise ValueError(f"Missing columns: {missing}")
    
    #2. Type casting 

    df["order_id"] = pd.to_numeric(df["order_id"], errors="coerce").astype("Int64")
    df["customer_id"] = pd.to_numeric(df["customer_id"], errors="coerce").astype("int64")
    df["subtotal"] = pd.to_numeric(df["subtotal"], errors= "coerce")
    df["tax"] = pd.to_numeric(df["tax"], errors='coerce')
    df["total"] = pd.to_numeric(df["total"], errors='coerce')
    df["order_ts"] = pd.to_datetime(df["order_ts"], errors="coerce")

    before = len(df)

    
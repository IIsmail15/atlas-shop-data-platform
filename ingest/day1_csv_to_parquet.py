import sys, uuid, time, json 
from pathlib import Path 
import pandas as pd 
import pytest 
import logs

#configuration for raw ,bronze, and logs directores 

BRONZE_ROOT = Path("data/bronze/orders")
RAW_ROOT = Path("data/raw") 
LOG_DIR = Path("logs")


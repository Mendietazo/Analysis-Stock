from pathlib import Path

# Ruta de config.py
SRC_DIR = Path(__file__).resolve().parent.parent

# project/
PROJECT_DIR = SRC_DIR.parent

DATA_DIR = PROJECT_DIR / "data"
RAW_DIR = DATA_DIR / "raw"
PROCESSED_DIR = DATA_DIR / "processed"
OUTPUT_DIR = PROJECT_DIR / "outputs"

# list of variables
# SRC_DIR,PROJECT_DIR,RAW_DIR,PROCESSED_DIR,OUTPUT_DIR

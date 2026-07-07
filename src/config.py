from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent

RAW_DATA = ROOT_DIR / "data" / "raw" / "hcstd_v1.csv"

PROCESSED_DATA = ROOT_DIR / "data" / "processed" / "hcstd_clean.csv"

RANDOM_STATE = 42
"""Load the OULAD tables into pandas DataFrames."""

print("The name of this file is:", __name__)

from pathlib import Path

import pandas as pd

# This file lives in <project>/src, and the data lives in <project>/data/raw
PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DATA_DIR = PROJECT_ROOT / "data" / "raw"


def load_student_info():
    """Read studentInfo.csv and return it as a pandas DataFrame."""
    file_path = RAW_DATA_DIR / "studentInfo.csv"
    return pd.read_csv(file_path)


if __name__ == "__main__":
    student_info = load_student_info()
    print(student_info.shape)
    print(student_info.head())
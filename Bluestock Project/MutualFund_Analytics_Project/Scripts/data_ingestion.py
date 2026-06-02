import pandas as pd
import os

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), os.pardir))
DATA_PATH = os.path.join(BASE_DIR, "Data", "Raw")

if not os.path.isdir(DATA_PATH):
    raise FileNotFoundError(f"Data directory not found: {DATA_PATH}")

files = [f for f in os.listdir(DATA_PATH) if f.endswith(".csv")]

for file in files:
    print("=" * 60)
    print("FILE:", file)

    file_path = os.path.join(DATA_PATH, file)
    if os.path.getsize(file_path) == 0:
        print("Skipping empty file:", file)
        continue

    try:
        df = pd.read_csv(file_path)
    except pd.errors.EmptyDataError:
        print("Skipping empty CSV file:", file)
        continue
    except Exception as e:
        print(f"Error reading {file}: {e}")
        continue

    print("\nShape:")
    print(df.shape)

    print("\nData Types:")
    print(df.dtypes)

    print("\nFirst 5 Rows:")
    print(df.head())

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nDuplicate Rows:")
    print(df.duplicated().sum())

    print("=" * 60)
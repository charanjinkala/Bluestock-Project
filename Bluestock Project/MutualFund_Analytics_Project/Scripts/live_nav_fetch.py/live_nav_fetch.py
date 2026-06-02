import os
import requests
import pandas as pd

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), os.pardir, os.pardir))
DATA_PATH = os.path.join(BASE_DIR, "Data", "Raw")
OUTPUT_FILE = os.path.join(DATA_PATH, "HDFC_Top100_Live_NAV.csv")

if not os.path.isdir(DATA_PATH):
    raise FileNotFoundError(f"Data directory not found: {DATA_PATH}")

url = "https://api.mfapi.in/mf/125497"

response = requests.get(url)

data = response.json()

print(data.keys())

print("Scheme:", data['meta']['scheme_name'])

nav_df = pd.DataFrame(data['data'])

nav_df.to_csv(OUTPUT_FILE, index=False)

print("Saved Successfully")
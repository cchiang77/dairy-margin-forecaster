import os
import requests
import pandas as pd
import matplotlib.pyplot as plt
from dotenv import load_dotenv

# 1. Load your API key (same as check_key.py)
load_dotenv()
api_key = os.getenv("NASS_API_KEY")

# 2. Where to send the request
url = "https://quickstats.nass.usda.gov/api/api_GET/"


def fetch_series(short_desc, out_path):
    params = {
        "key": api_key,
        "short_desc": short_desc,
        "agg_level_desc": "NATIONAL",
        "freq_desc": "MONTHLY",
        "year__GE": "2000",
        "format": "JSON",
    }
    response = requests.get(url, params=params, timeout=60)
    response.raise_for_status()
    rows = response.json()["data"]

    df = pd.DataFrame(rows)
    df = df[["year", "begin_code", "Value"]]
    df["date"] = pd.to_datetime(df["year"].astype(str) + "-" + df["begin_code"] + "-01")
    df["price"] = pd.to_numeric(df["Value"].str.replace(",", ""))
    df = df[["date", "price"]].sort_values("date").reset_index(drop=True)

    df.to_csv(out_path, index=False)
    return df

# Fetch each series
milk = fetch_series("MILK - PRICE RECEIVED, MEASURED IN $ / CWT", "data/processed/milk_prices.csv")
corn = fetch_series("CORN, GRAIN - PRICE RECEIVED, MEASURED IN $ / BU", "data/processed/corn_prices.csv")
hay = fetch_series("HAY, ALFALFA - PRICE RECEIVED, MEASURED IN $ / TON", "data/processed/alfalfa_prices.csv")

# Check the results
print("milk:", len(milk), "corn:", len(corn), "hay:", len(hay))
print(corn.tail())
print(hay.tail())

# Plot milk
plt.plot(milk["date"], milk["price"])
plt.title("U.S. All-Milk Price Received, 2000-2026")
plt.xlabel("Date")
plt.ylabel("$ per cwt")
plt.savefig("milk_prices.png")
plt.show()
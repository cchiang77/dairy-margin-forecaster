import os
import requests
from dotenv import load_dotenv

# 1. Load your API key (same as check_key.py)
load_dotenv()
api_key = os.getenv("NASS_API_KEY")

# 2. Where to send the request
url = "https://quickstats.nass.usda.gov/api/api_GET/"

# 3. The filters, as a dictionary
params = {
    "key": api_key,
    "short_desc": "MILK - PRICE RECEIVED, MEASURED IN $ / CWT",
    "agg_level_desc": "NATIONAL",
    "freq_desc": "MONTHLY",
    "year__GE": "2000",
    "format": "JSON",
}

# 4. Send the request and stop if it failed
response = requests.get(url, params=params)
response.raise_for_status()

# 5. Pull out the list of rows
rows = response.json()["data"]

# 6. Look at what came back
print(len(rows))   # how many rows
print(rows[0])   # the first row
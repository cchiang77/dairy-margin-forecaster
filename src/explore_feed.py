# Soybean meal: commodity "Soybean meal, high protein", Monthly,
# Central Illinois, $/ton, 1983-2026, 524 rows.
# TODO: check if "year" is calendar or marketing year (Oct-Sep)

import pandas as pd

df = pd.read_csv("data/raw/feed-grains-yearbook-all-years.csv")

sbm = df[ df["commodity"] == "Soybean meal, high protein" ].copy()
sbm = sbm[sbm["frequency"] == "Monthly"]

sbm["date"] = pd.to_datetime(sbm["year"].astype(str) + "-" + sbm["timeperiod"] + "-01", format="%Y-%b-%d")

sbm = sbm.rename(columns={"amount": "price"})
sbm = sbm[["date", "price"]].sort_values("date").reset_index(drop=True)

print(sbm.head())
print(sbm.tail())
print(sbm.shape)

all_months = pd.date_range(start=sbm["date"].min(), end=sbm["date"].max(), freq="MS")
missing = all_months[~all_months.isin(sbm["date"])]
print(missing)

sbm = sbm.set_index("date")

sbm = sbm.reindex(all_months)
print(sbm.shape)

sbm["filled"] = sbm["price"].isna()
print(sbm[sbm["filled"]])

sbm["price"] = sbm["price"].interpolate()
print(sbm[sbm["filled"]])

sbm = sbm.reset_index(names="date")

sbm.to_csv("data/processed/soybean_meal_prices.csv", index=False)

print(sbm.shape)
print(sbm.head())
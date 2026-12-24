import pandas as pd

df = pd.read_csv("data/raw/feed-grains-yearbook-all-years.csv")

print(df["commodity"].unique())

sbm = df[ df["commodity"] == "Soybean meal, high protein" ]
sbm = sbm[sbm["frequency"] == "Monthly"]

print(sbm.shape)
print(sbm["timeperiod"].unique())
print(sbm["year"].min())
print(sbm["year"].max())
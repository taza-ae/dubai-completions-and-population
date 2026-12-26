import csv
from statistics import mean

with open("data.csv", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
units = sum(int(r["project_units"]) for r in rows)
added = int(rows[-1]["population_end"]) - int(rows[0]["population_start"])
pooled = 1000 * units / added
simple = mean(float(r["units_per_1000_added"]) for r in rows)
print("Seven-year pooled ratio", round(pooled, 1))
print("Equal weight per year", round(simple, 1))
assert (units, added) == (205975, 1388025)
assert round(pooled, 1) == 148.4 and round(simple, 1) == 211.3
for offset in range(len(rows)-2):
    window = rows[offset:offset+3]
    ratio = 1000 * sum(int(r["project_units"]) for r in window) / sum(int(r["net_change"]) for r in window)
    print(window[0]["year"], window[-1]["year"], round(ratio,1))

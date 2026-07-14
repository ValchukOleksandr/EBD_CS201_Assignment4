import csv
import json

sales = []
with open("global_sales.csv", "r", encoding="utf-8", newline="") as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        sales.append(row)

with open("regional_tariffs.json", "r", encoding="utf-8") as json_file:
    tariffs = json.load(json_file)

for sale in sales:
    if sale["quantity"] == "N/A":
        sale["quantity"] = 0
    if sale["revenue"] == "N/A":
        sale["revenue"] = 0
    sale["quantity"] = float(sale["quantity"])
    sale["revenue"] = float(sale["revenue"])

for region in tariffs:
    if tariffs[region] == "N/A":
        tariffs[region] = 0



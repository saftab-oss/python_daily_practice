import csv
from pathlib import Path

input_path = Path("metrics.csv")
output_path = Path("hotspot.csv")

hotspots=[]
with open(input_path, newline="") as f:
    reader = csv.DictReader(f)
    for row in reader:
        if int(row["cpu"]) >= 80:
            hotspots.append({"host": row["host"], "cpu": row["cpu"]})
# create a small dictionary { key: row["host"] value}


with open(output_path, "w",newline="") as f:
    writer=csv.DictWriter(f, fieldnames=["host", "cpu"])
    writer.writeheader()
    writer.writerows(hotspots)
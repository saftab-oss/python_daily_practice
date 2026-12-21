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

    """
============================================================
PYTHON CSV MODULE — QUICK CHEAT SHEET
============================================================

1. ALWAYS USE newline=""
   with open("file.csv", newline="") as f:
   - Prevents blank lines and formatting bugs across OSes.

2. ALL VALUES ARE STRINGS
   - csv reads everything as text (e.g., "85", not 85).
   - Wrap in int() or float() before doing math/comparisons:
     if int(row["cpu"]) >= 80:

3. READING
   - csv.reader(f)
     * Gives each row as a LIST: ["web1", "85", "40"]
     * Access by index position: row[0], row[1]
     * Must skip header manually: header = next(reader)

   - csv.DictReader(f)   <-- preferred for clarity
     * Reads first row as header automatically.
     * Gives each row as a DICT: {"host": "web1", "cpu": "85"}
     * Access by column name: row["host"], row["cpu"]

4. WRITING
   - csv.writer(f)
     * Takes a LIST per row: ["web1", "85"]
     * Relies on column order — NO writeheader() method.

   - csv.DictWriter(f, fieldnames=["host", "cpu"])   <-- preferred
     * Takes a DICT per row: {"host": "web1", "cpu": "85"}
     * Matches keys to fieldnames automatically (order doesn't matter).
     * Call writer.writeheader() ONCE before writing data rows.

5. ONE ROW vs. MANY ROWS
   - writer.writerow(row)    -> writes 1 single row (used inside loops)
   - writer.writerows(rows)  -> writes a whole list of rows in 1 call

6. AUTOMATIC QUOTING
   - csv strips Python string quotes when writing.
   - It ONLY adds quotes in the file if a value contains a comma,
     quote, or newline:  web1,"high load, investigating"

7. REAL-WORLD FILTER PATTERN
   Read (DictReader) -> Filter/Convert (int) -> Append to list -> Write (DictWriter + writerows)
   Reading (csv.reader vs csv.DictReader): They both read one row at a time. The only difference is the shape they hand you each row in:

csv.reader(f) hands you a list → ["web1", "85"] (you use row[0])

csv.DictReader(f) hands you a dict → {"host": "web1", "cpu": "85"} (you use row["host"])

Writing (writerow vs writerows): Those are just how many rows you write at once, and both csv.writer and csv.DictWriter have them:

writerow(row) → writes 1 row at a time.

writerows(rows) → writes a list of rows all at once.
============================================================
"""
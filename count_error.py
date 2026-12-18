from pathlib import Path

log_file = Path("app.log")
output_file = Path("error-count.txt")

count = 0

with open(log_file, "r") as f: #open logfile (app.log) and "r" means read
    for line in f:
        if "ERROR" in line:
            count = count + 1

output_file.write_text(str(count))
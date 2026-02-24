import os
import csv

script_dir = os.path.dirname(os.path.abspath(__file__))
log_path = os.path.join(script_dir, "server.log")
csv_path = os.path.join(script_dir, "alerts.csv")

try:
    with open(log_path, "r", encoding="utf-8") as log_file:
        lines = log_file.readlines()
except FileNotFoundError:
    print(f"Error: Could not find '{log_path}'. Please make sure server.log exists.")
    exit(1)

errors = []
for line_num, line in enumerate(lines, start=1):
    stripped = line.strip()
    if not stripped:
        continue
    # Each line format: "2026-02-23 08:10:33 ERROR Database connection timeout"
    parts = stripped.split(None, 3)  # date, time, level, message
    if len(parts) >= 3 and parts[2] == "ERROR":
        timestamp = parts[0] + " " + parts[1]
        level = parts[2]
        message = parts[3] if len(parts) == 4 else ""
        errors.append((line_num, timestamp, level, message))

with open(csv_path, "w", newline="", encoding="utf-8") as csv_file:
    writer = csv.writer(csv_file)
    writer.writerow(["Line Number", "Timestamp", "Level", "Message"])
    writer.writerows(errors)

print(f"Found {len(errors)} error(s). Saved to alerts.csv.")

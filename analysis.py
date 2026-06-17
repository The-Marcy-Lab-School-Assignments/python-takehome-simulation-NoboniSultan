import csv

rows = []

with open('nyc_311_requests.csv') as f:
    reader = csv.DictReader(f)
    for row in reader:
        rows.append(row)

# Q1: Count open requests
open_count = 0
for row in rows:
    if row['resolution_status'] == 'Open':
        open_count += 1

# Q2: Most common complaint type
complaint_counts = {}
for row in rows:
    complaint = row['complaint_type']
    if complaint not in complaint_counts:
        complaint_counts[complaint] = 0
    complaint_counts[complaint] += 1

most_common_complaint = max(complaint_counts, key=lambda c: complaint_counts[c])
most_common_count = complaint_counts[most_common_complaint]

# Q3: Requests per borough (alphabetical)
borough_counts = {}
for row in rows:
    borough = row['borough']
    if borough not in borough_counts:
        borough_counts[borough] = 0
    borough_counts[borough] += 1
sorted_boroughs = sorted(borough_counts.keys())

# Build output
lines = []

lines.append(f"Open requests: {open_count}")
lines.append("")
lines.append(f"Most common complaint type: {most_common_complaint} ({most_common_count} requests)")
lines.append("")
lines.append("Requests per borough:")
for borough in sorted_boroughs:
    lines.append(f"- {borough}: {borough_counts[borough]}")

output = "\n".join(lines) + "\n"

with open('output.txt', 'w') as f:
    f.write(output)

print("Output saved to output.txt")


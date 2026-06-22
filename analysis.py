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

# Q4: Complaint types sorted highest to lowest
sorted_complaints = sorted(complaint_counts, key=lambda c: complaint_counts [c], reverse=True)

#Q5: Borough with most open requests
open_by_borough = {}
for row in rows:
    if row['resolution_status'] == 'Open':
        borough = row['borough']
        if borough not in open_by_borough:
            open_by_borough[borough] = 0
        open_by_borough[borough] += 1

most_open_borough = max(open_by_borough, key=lambda b: open_by_borough[b])
most_open_count = open_by_borough[most_open_borough]

#Q6: Closure rate by borough
closed_by_borough = {}
for row in rows:
    if row['resolution_status'] == 'Closed':
        borough = row['borough']
        if borough not in closed_by_borough:
            closed_by_borough[borough] = 0
        closed_by_borough[borough] += 1

#Q7: Tope 3 borough by total requests (ties broken alphabetically)
sorted_by_total = sorted(borough_counts, key=lambda b: (-borough_counts[b], b))
top_3 = sorted_by_total[:3]

# Build output
lines = []

# Part 1
lines.append(f"Open requests: {open_count}")
lines.append("")
lines.append(f"Most common complaint type: {most_common_complaint} ({most_common_count} requests)")
lines.append("")
lines.append("Requests per borough:")
for borough in sorted_boroughs:
    lines.append(f"- {borough}: {borough_counts[borough]}")

# Part 2
lines.append("")
lines.append("Requests by complaint type:")
for complaint in sorted_complaints:
    lines.append(f"- {complaint}: {complaint_counts[complaint]}")

lines.append("")
lines.append(f"Borough with most open requests: {most_open_borough} ({most_open_count} open)")

lines.append("")
lines.append("Closure rate by borough:")
for borough in sorted_boroughs:
    rate = closed_by_borough[borough] / borough_counts[borough] * 100
    lines.append(f"- {borough}: {rate:.1f}%")
lines.append("")
lines.append("Top 3 boroughs by total requests:")
for i, borough in enumerate(top_3):
    lines.append(f"{i + 1}. {borough} ({borough_counts[borough]} requests)")

output = "\n".join(lines) + "\n"

with open('output.txt', 'w') as f:
    f.write(output)

print("Output saved to output.txt")




import sys

log_file = sys.argv[1]
output_file = sys.argv[2]

referrers = []
counts = []

f = open(log_file, "r")

for line in f:

    # Must contain status 404
    if " 404 " not in line:
        continue

    # Extract the referrer using the 3rd and 4th double quotes
    quote_count = 0
    quote_start = -1
    quote_end = -1

    i = 0
    while i < len(line):
        if line[i] == '"':
            quote_count += 1
            if quote_count == 3:
                quote_start = i + 1
            elif quote_count == 4:
                quote_end = i
                break
        i += 1

    # Skip malformed lines
    if quote_start == -1 or quote_end == -1:
        continue

    ref = line[quote_start:quote_end]

    # Skip direct requests
    if ref == "-":
        continue

    # Count in parallel lists
    found = False
    i = 0
    while i < len(referrers):
        if referrers[i] == ref:
            counts[i] += 1
            found = True
            break
        i += 1

    if not found:
        referrers.append(ref)
        counts.append(1)

f.close()

# Bubble sort by count descending
n = len(referrers)
i = 0
while i < n - 1:
    j = 0
    while j < n - 1 - i:
        if counts[j] < counts[j + 1]:
            temp = counts[j]
            counts[j] = counts[j + 1]
            counts[j + 1] = temp

            temp = referrers[j]
            referrers[j] = referrers[j + 1]
            referrers[j + 1] = temp
        j += 1
    i += 1

# Write output
out = open(output_file, "w")
out.write("referrer\tcount\n")

i = 0
while i < len(referrers):
    out.write(referrers[i] + "\t" + str(counts[i]) + "\n")
    i += 1

out.close()
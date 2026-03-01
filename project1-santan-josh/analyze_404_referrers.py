import sys

log_file = sys.argv[1]
output_file = sys.argv[2]

refs = []
counts = []

f = open(log_file, "r")

for line in f:


    if " 404 " not in line:
        continue

    quote_positions = []
    i = 0
    while i < len(line):
        if line[i] == '"':
            quote_positions.append(i)
        i += 1

    if len(quote_positions) < 4:
        continue

    start = quote_positions[2] + 1
    end = quote_positions[3]

    ref = line[start:end]

    if ref == "-":
        continue

    found = False
    i = 0
    while i < len(refs):
        if refs[i] == ref:
            counts[i] += 1
            found = True
            break
        i += 1

    if not found:
        refs.append(ref)
        counts.append(1)

f.close()

n = len(refs)
i = 0


while i < n - 1:
    j = 0
    while j < n - 1 - i:
        if counts[j] < counts[j+1]:
            temp = counts[j]
            counts[j] = counts[j+1]
            counts[j+1] = temp

            temp = refs[j]
            refs[j] = refs[j+1]
            refs[j+1] = temp
        j += 1
    i += 1

# --- Write output ---
out = open(output_file, "w")
out.write("referrer\tcount\n")

i = 0
while i < len(refs):
    out.write(refs[i] + "\t" + str(counts[i]) + "\n")
    i += 1

out.close()
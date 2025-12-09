# DAY 5 PART 1 CODE:

with open("input.txt") as file:
    raw = file.read()

rangeSection, entrySection = raw.split("\n\n")
ranges = rangeSection.split("\n")
entries = entrySection.split("\n")
freshEntries = 0

for entry in entries:
    for bound in ranges:
        lower, upper = bound.split("-")
        if int(lower) <= int(entry) <= int(upper):
            freshEntries += 1
            break

print(freshEntries)

# DAY 5 PART 2 CODE:

with open("input.txt") as file:
    raw = file.read()

rangeSection, entrySection = raw.split("\n\n")
unfiltered = rangeSection.split("\n")
ranges = [(int(lower), int(upper)) for bound in unfiltered for lower, upper in [bound.split("-")]]
freshEntries = 0

ranges.sort()

merged = []
for lower, upper, in ranges:
    if merged and lower <= merged[-1][1]:
        merged[-1] = (min(merged[-1][0], lower), max(merged[-1][1], upper))
    else:
        merged.append((lower, upper))

for lower, upper in merged:
    freshEntries += ((upper - lower) + 1)

print(freshEntries)
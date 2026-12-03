import re

fileName = "Puzzles/day1.txt"

with open(fileName, encoding="utf-8") as file:
    lines = [line.rstrip() for line in file]

ids = {}

for line in lines:
    print(line)
    if re.match(r"\d+", str(line)):
        if not ids.__contains__(str(line)):
            ids.update({str(line):1})
        else:
            ids.update({str(line):ids[str(line)]+1})

print(ids)
sorted_values = sorted(ids.values(), reverse=True)
print(sorted_values)

outputValue = 1

for key, value in ids.items():
    if value == sorted_values[0] or value == sorted_values[1] or value == sorted_values[2]:
        outputValue *= int(key)
        print(f"{key} -> {value}")

print(outputValue)


import re

fileName = "Puzzles/day2.txt"

with open(fileName, encoding="utf-8") as file:
    lines = [line.rstrip() for line in file]

waypoints = ["r", "o", "y", "g", "b", "v"]

currentPos = 0
totalPos = 0

program = re.findall(r"\w", str(lines[0]))

for char in program:
    #print(char)
    #print(waypoints.index(char))
    nextPos = waypoints.index(char)
    if currentPos < nextPos:
        totalPos += nextPos - currentPos
        currentPos = nextPos
    else:
        totalPos += nextPos + len(waypoints) - currentPos
        currentPos = nextPos

print(totalPos)

# DAY 4 PART 1 CODE:

with (open('input.txt') as file):
    raw = file.read()

array = [[char for char in line] for line in raw.splitlines()]
neighbors = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (1, -1), (1, 0), (1, 1), (0, 1)]
rows, cols = len(array), len(array[0])
liftTotal = 0

for y in range(len(array)):
    for x in range(len(array[y])):
        rollTotal = 0
        if array[y][x] == ".":
            continue
        for yDif, xDif in neighbors:
            if 0 <= x + xDif < cols and 0 <= y + yDif < rows and array[y + yDif][x + xDif] == "@":
                rollTotal += 1
        if rollTotal < 4:
            liftTotal += 1

print(liftTotal)

# DAY 4 PART 2 CODE:

with (open('input.txt') as file):
    raw = file.read()

array = [[char for char in line] for line in raw.splitlines()]
neighbors = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (1, -1), (1, 0), (1, 1), (0, 1)]
rows, cols = len(array), len(array[0])
liftTotal = 0
final = False

while not final:
    liftCords = []
    for y in range(len(array)):
        for x in range(len(array[y])):
            rollTotal = 0
            if array[y][x] == ".":
                continue
            for yDif, xDif in neighbors:
                if 0 <= x + xDif < cols and 0 <= y + yDif < rows and array[y + yDif][x + xDif] == "@":
                    rollTotal += 1
            if rollTotal < 4:
                liftTotal += 1
                liftCords.append((y, x))

    final = True if len(liftCords) == 0 else False
    for y, x in liftCords:
        array[y][x] = "."

print(liftTotal)
# DAY 3 PART 1 CODE:

with open("input.txt") as file:
    raw = file.read()

shelves = raw.split("\n")

total = 0

for shelf in shelves:
    numOne, numTwo = ("0", 0), "0"
    for index, char in enumerate(shelf[:-1]):
        if int(char) > int(numOne[0]):
            numOne = (char, index)
    for char in shelf[numOne[1]+1:]:
        if int(char) > int(numTwo):
            numTwo = char
    total = total + int(numOne[0] + numTwo)
print(f"Part 1: {total}")

# DAY 3 PART 2 CODE:

with open("input.txt") as file:
    raw = file.read()

shelves = raw.split("\n")

placeValues = 12
total = 0

for shelf in shelves:
    numbers = [("0", 0) for _ in range(placeValues)]
    numToAdd = ""
    for place in range(placeValues):
        start = numbers[place - 1][1] + 1 if place > 0 else 0
        end = -((placeValues - 1) - place) or None
        for offset, char in enumerate(shelf[start:end]):
            abs_index = start + offset
            if int(char) > int(numbers[place][0]):
                numbers[place] = (char, abs_index)
        numToAdd = numToAdd + numbers[place][0]

    total = total + int(numToAdd)

print(f"Part 2: {total}")
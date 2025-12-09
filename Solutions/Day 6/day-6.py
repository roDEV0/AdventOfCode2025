# DAY 6 PART 1 CODE:

with open("input.txt") as file:
    raw = file.read()

array = [[num for num in line.split(" ") if num] for line in raw.split("\n")]
cols = len(array[0])
cumulative = 0

for col in range(cols):
    operation = array[-1][col]
    numbers = []
    for row in range(len(array[:-1])):
        numbers.append(int(array[row][col]))
    if operation == "*":
        total = 1
        for num in numbers:
            total *= num
    if operation == "+":
        total = sum(numbers)
    cumulative += total
print(cumulative)

# DAY 6 PART 2 CODE:

with open("input.txt") as file:
    raw = file.read()

cumulative = 0
array = [[char for char in list(line)] for line in raw.split("\n")]
numbers = ["" for _ in range(len(max(array, key=len)))]
for line in range(len(array[:-1])):
    for num in range(len(array[line])):
        numbers[num] = numbers[num] + array[line][num].replace(' ', '')

numGroups = []
current = []
for num in numbers:
    if num == "":
        numGroups.append(current)
        current = []
    else:
        current.append(num)
numGroups.append(current)

operations = [operand for operand in array[-1] if operand != " "]

for group in range(len(operations)):
    if operations[group] == "*":
        total = 1
        for num in numGroups[group]:
            total *= int(num)
    if operations[group] == "+":
        total = sum([int(num) for num in numGroups[group]])
    cumulative += total
print(cumulative)
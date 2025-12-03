# DAY 2 PART 1 CODE:

with open("input.txt") as file:
    raw = file.read()
    ranges = raw.split(",")
    fullList = []

    for numRange in ranges:
        lower, upper = numRange.split("-")
        for num in range(int(lower), int(upper) + 1):
            numMidpoint = len(str(num)) // 2
            if str(num)[:numMidpoint] == str(num)[numMidpoint:]:
                fullList.append(num)
    print(sum(fullList))

# DAY 2 PART 2 CODE:

# I know, I know, I am cheating by using libraries, so I re-programmed the wrap function below
import textwrap

with open("input.txt") as file:
    raw = file.read()
    ranges = raw.split(",")
    fullList = []

    for numRange in ranges:
        lower, upper = numRange.split("-")
        for num in range(int(lower), int(upper) + 1):
            for i in range(len(str(num))):
                tempStr = str(num)[:i+1]
                numMidpoint = len(tempStr) // 2
                if tempStr[:numMidpoint] == tempStr[numMidpoint:]:
                    evenlySplit = textwrap.wrap(str(num), len(tempStr[:numMidpoint]))
                    if all(split == tempStr[:numMidpoint] for split in evenlySplit):
                        if num not in fullList:
                            fullList.append(num)
                            print(f"Number {num} contains {tempStr[:numMidpoint]} more than once")
    print(sum(fullList))

# Here it is... NO COMPLAINTS!!!
def split_text(string, length):
    returnList = []
    for i in range(len(string)//length):
        returnList.append(string[:(i+1)*length])
    return returnList
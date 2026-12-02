# day 2 27 minutes
from helper import *

# part 1
file = read_line("day_2.txt")

path = ["r", "o", "y", "g", "b", "v", "r", "o", "y", "g", "b", "v"]
path_lookup = {"r":0 , "o":1 , "y":2 , "g":3 , "b":4 , "v":5 }

count = 0

current = "r"

for line in file:
    for target in line:
        steps = 1
        offset = path_lookup[current] + steps
        while (target != path[offset]):
            steps += 1
            offset = path_lookup[current] + steps
        count += steps
        current = target

print(count)


# part 2

IDs = {"r":0 , "o":0 , "y":0 , "g":0 , "b":0 , "v":0 }
for line in file:
    for target in line:
        ID = target
        if ID in IDs:
            IDs[ID] += 1
        else:
            IDs.update({ID:1})


new_instruction_set = "r" * IDs["r"] +  "v" * IDs["v"] +  "b" * IDs["b"] +  "g" * IDs["g"] +  "y" * IDs["y"] +  "o" * IDs["o"]


count = 0

current = "r"

for target in new_instruction_set:
        steps = 1
        offset = path_lookup[current] + steps
        while (target != path[offset]):
            steps += 1
            offset = path_lookup[current] + steps
        count += steps
        current = target

print(count)
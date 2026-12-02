# day 1: 28 minutes
from helper import *

# Part 1

file = read_line(f"day_1.txt")
IDs = {}
for line in file:
    ID = line[0:-1]
    if ID in IDs:
        IDs[ID] += 1
    else:
        IDs.update({ID:1})

top_three = []
for ID in sorted(IDs, key=IDs.get, reverse=True):
    if len(top_three) < 3:
        print(ID, IDs[ID])
        top_three.append(int(ID))

print(top_three)
total = 1
for x in range(3):
    total = total * top_three[x]

print(total)

# Part 2
bottom_three = []
for ID in sorted(IDs, key=IDs.get, reverse=False):
    if len(bottom_three) < 3:
        print(ID, IDs[ID])
        bottom_three.append(int(ID))

print(bottom_three)
total = 1
for x in range(3):
    total = total * bottom_three[x]

print(total)

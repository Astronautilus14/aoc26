from collections import defaultdict
from functools import reduce

prog = list(open("inp.txt").readline())

pattern = "roygbv"

prog.sort(key=lambda x: "rvbgyo".index(x))

pos = 0
c = 0

for waypoint in prog:
    for i in range(1, len(pattern)+1):
        nextPos = (pos+i) % len(pattern)
        if pattern[nextPos] == waypoint:
            c += i
            pos = nextPos
            break

print(c)

# One line - real input

print(6*len(open("inp.txt").readline())-5)

# One line - every input

print(6 * len(open("inp.txt").readline()) - 5 + sum(iter(lambda x=iter(1 if char not in open("inp.txt").readline() else 0 for char in "oygbvr"): next(x), 0)))
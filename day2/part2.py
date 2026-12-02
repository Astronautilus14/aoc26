from collections import defaultdict


prog = list(open("example1.txt").readline())

pattern = "roygbv"

prog.sort(key=lambda x: "rvbgyo".index(x))

pos = 0
c = 0

for waypoint in prog:
    for i in range(1, len(pattern)+1):
        next = (pos+i) % len(pattern)
        if pattern[next] == waypoint:
            print(i)
            c += i
            pos = next
            break

print(c)

# One line

print(6*len(open("inp.txt").readline())-5)
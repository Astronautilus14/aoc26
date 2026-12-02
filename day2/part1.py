prog = open("inp.txt").readline()

pattern = "roygbv"

c = 0
pos = 0

for waypoint in prog:
    for i in range(1, len(pattern)+1):
        next = (pos+i) % len(pattern)
        if pattern[next] == waypoint:
            c += i
            pos = next
            break

print(c)

# One line

print(sum([abs("roygbv".index(w1)-"roygbv".index(w2)) if "roygbv".index(w1)-"roygbv".index(w2) < 0 else 6 - "roygbv".index(w1) + "roygbv".index(w2) for w1, w2 in zip("r"+open("inp.txt").readline()[:-1], open("inp.txt").readline())]))
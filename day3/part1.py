from itertools import combinations

g = [list(row) for row in open("inp.txt").read().splitlines()]

cordsPerRow = []
cords = set()

for i, row in enumerate(g):
    r = []
    for j, cell in enumerate(row):
        if cell == '#':
            r.append((i,j))
            cords.add((i,j))
    cordsPerRow.append(r)

c = 0

for row in cordsPerRow:
    for (r1, c1), (r2, c2) in combinations(row, 2):
        r = abs(c2 - c1)
        if (r1+r, c1) in cords and (r2+r, c2) in cords:
            c += 1

print(c)
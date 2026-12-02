from collections import Counter
from math import prod

ids = [int(x) for x in open("inp.txt").read().splitlines()]

print(prod([x[0] for x in Counter(ids).most_common()[-3:]]))

# One line

print(prod([x[0] for x in Counter([int(x) for x in open("inp.txt").read().splitlines()]).most_common()[-3:]]))
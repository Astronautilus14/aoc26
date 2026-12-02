import random

pattern = "roygbv"

out = "".join([random.choice(pattern) for _ in range(1000)])

print(out)
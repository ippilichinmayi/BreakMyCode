import random
import sys

seed, max_n, max_value = map(int, sys.argv[1:])
random.seed(seed)

n = random.randint(1, max_n)
print(n)
for _ in range(n):
    start = random.randint(0, max_value - 1)
    print(start, random.randint(start + 1, max_value))

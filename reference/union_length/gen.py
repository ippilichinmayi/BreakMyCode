import random
import sys

seed, max_n, max_value = map(int, sys.argv[1:])
random.seed(seed)

n = random.randint(1, max_n)
print(n)
for _ in range(n):
    left = random.randint(-max_value, max_value - 1)
    print(left, random.randint(left + 1, max_value))

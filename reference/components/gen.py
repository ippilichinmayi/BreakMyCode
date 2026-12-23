import random
import sys

seed, max_n, max_value = map(int, sys.argv[1:])
random.seed(seed)

n = random.randint(1, max_n)
m = random.randint(0, max_n)
print(n, m)
for _ in range(m):
    print(random.randint(1, n), random.randint(1, n))

import random
import sys

seed, max_n, max_value = map(int, sys.argv[1:])
random.seed(seed)

n = random.randint(1, max_n)
print(n, random.randint(1, max_value))
print(*[random.randint(1, max_value) for _ in range(n)])
print(*[random.randint(1, max_value) for _ in range(n)])

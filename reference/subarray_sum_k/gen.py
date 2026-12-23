import random
import sys

seed, max_n, max_value = map(int, sys.argv[1:])
random.seed(seed)

n = random.randint(1, max_n)
print(n, random.randint(-max_value, max_value))
print(*[random.randint(-max_value, max_value) for _ in range(n)])

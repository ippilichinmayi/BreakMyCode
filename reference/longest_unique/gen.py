import random
import sys

seed, max_n, max_value = map(int, sys.argv[1:])
random.seed(seed)

n = random.randint(1, max_n)
letters = "abcdefghijklmnopqrstuvwxyz"[:max(1, min(26, max_value))]
print("".join(random.choice(letters) for _ in range(n)))

import random
import sys

seed, max_n, max_value = map(int, sys.argv[1:])
random.seed(seed)

n = random.randint(1, max_n)
m = random.randint(1, max_n)
grid = [[random.choice("..#") for _ in range(m)] for _ in range(n)]
grid[0][0] = grid[-1][-1] = "."
print(n, m)
for row in grid:
    print("".join(row))

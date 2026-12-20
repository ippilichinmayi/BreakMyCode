import random
import sys

s, max_n, mxval = map(int, sys.argv[1:])
random.seed(s)

n = random.randint(1, max_n)
a = [random.randint(-mxval, mxval) for _ in range(n)]

print(n)
print(*a)
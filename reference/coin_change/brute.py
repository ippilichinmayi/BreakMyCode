# Grow the set of reachable sums one coin at a time.
n, target = map(int, input().split())
coins = list(map(int, input().split()))
sums = {0}
used = 0
while target not in sums and used <= target:
    sums = {s + c for s in sums for c in coins if s + c <= target}
    used += 1
print(used if target in sums else -1)

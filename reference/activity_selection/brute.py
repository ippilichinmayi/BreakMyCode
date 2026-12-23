# Try every subset of activities.
n = int(input())
acts = sorted(tuple(map(int, input().split())) for _ in range(n))
best = 0
for mask in range(1 << n):
    chosen = [acts[i] for i in range(n) if mask >> i & 1]
    if all(x[1] <= y[0] for x, y in zip(chosen, chosen[1:])):
        best = max(best, len(chosen))
print(best)

# Try every subset of items.
n, W = map(int, input().split())
w = list(map(int, input().split()))
v = list(map(int, input().split()))
best = 0
for mask in range(1 << n):
    chosen = [i for i in range(n) if mask >> i & 1]
    if sum(w[i] for i in chosen) <= W:
        best = max(best, sum(v[i] for i in chosen))
print(best)

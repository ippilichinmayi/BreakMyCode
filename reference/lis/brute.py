# Try every subsequence.
n = int(input())
a = list(map(int, input().split()))
best = 0
for mask in range(1 << n):
    sub = [a[i] for i in range(n) if mask >> i & 1]
    if all(x < y for x, y in zip(sub, sub[1:])):
        best = max(best, len(sub))
print(best)

# Try every subsequence of a and look for it in b.
n, m = map(int, input().split())
a = list(map(int, input().split()))
b = list(map(int, input().split()))
best = 0
for mask in range(1 << n):
    sub = [a[i] for i in range(n) if mask >> i & 1]
    rest = iter(b)
    if all(x in rest for x in sub):
        best = max(best, len(sub))
print(best)

n, W = map(int, input().split())
w = list(map(int, input().split()))
v = list(map(int, input().split()))
items = sorted(zip(w, v), key=lambda t: t[1] / t[0], reverse=True)
total = 0
left = W
for wi, vi in items:
    if wi <= left:
        total += vi
        left -= wi
print(total)

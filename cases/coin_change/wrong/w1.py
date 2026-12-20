n, target = map(int, input().split())
used = 0
for c in sorted(map(int, input().split()), reverse=True):
    used += target // c
    target %= c
print(used if target == 0 else -1)

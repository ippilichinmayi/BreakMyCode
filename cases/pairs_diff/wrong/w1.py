n, k = map(int, input().split())
a = list(map(int, input().split()))
s = set(a)
count = 0
for x in s:
    if x + k in s:
        count += 1
print(count)

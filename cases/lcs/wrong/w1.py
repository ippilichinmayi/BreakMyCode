n, m = map(int, input().split())
a = list(map(int, input().split()))
b = list(map(int, input().split()))
pos = 0
count = 0
for x in a:
    for k in range(pos, m):
        if b[k] == x:
            count += 1
            pos = k + 1
            break
print(count)

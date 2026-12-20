n, k = map(int, input().split())
a = list(map(int, input().split()))
count = 0
for i in range(n):
    for j in range(n):
        if i != j and abs(a[i] - a[j]) == k:
            count += 1
print(count)

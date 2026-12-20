n = int(input())
a = list(map(int, input().split()))
last = a[0]
count = 1
for x in a[1:]:
    if x > last:
        count += 1
        last = x
print(count)

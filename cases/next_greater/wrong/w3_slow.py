# Bug: correct answers, but O(n^2), so it is too slow for n = 200000.
n = int(input())
a = list(map(int, input().split()))
ans = []
for i in range(n):
    found = -1
    for j in range(i + 1, n):
        if a[j] > a[i]:
            found = a[j]
            break
    ans.append(found)
print(*ans)

# Bug: never sorts the intervals.
n = int(input())
a = [tuple(map(int, input().split())) for _ in range(n)]
total = 0
end = a[0][0]
for l, r in a:
    total += max(0, r - max(l, end))
    end = max(end, r)
print(total)

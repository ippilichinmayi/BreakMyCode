# Bug: a short interval inside a long one pulls the end back.
n = int(input())
a = sorted(tuple(map(int, input().split())) for _ in range(n))
total = 0
end = a[0][0]
for l, r in a:
    total += max(0, r - max(l, end))
    end = r
print(total)

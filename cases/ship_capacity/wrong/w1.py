# Bug: search starts at 1, so a capacity below the heaviest package can pass.
n, d = map(int, input().split())
w = list(map(int, input().split()))
lo, hi = 1, sum(w)
while lo < hi:
    mid = (lo + hi) // 2
    days, load = 1, 0
    for x in w:
        if load + x > mid:
            days += 1
            load = 0
        load += x
    if days <= d:
        hi = mid
    else:
        lo = mid + 1
print(lo)

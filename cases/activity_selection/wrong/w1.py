# Bug: picks by earliest start instead of earliest end.
n = int(input())
acts = sorted(tuple(map(int, input().split())) for _ in range(n))
last = count = 0
for s, e in acts:
    if s >= last:
        count += 1
        last = e
print(count)

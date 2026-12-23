# Bug: misses subarrays that start at the first element.
n, k = map(int, input().split())
seen = {}
total = count = 0
for x in map(int, input().split()):
    total += x
    count += seen.get(total - k, 0)
    seen[total] = seen.get(total, 0) + 1
print(count)

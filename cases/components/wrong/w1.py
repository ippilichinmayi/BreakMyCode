# Bug: stores each edge in one direction only.
n, m = map(int, input().split())
adj = [[] for _ in range(n + 1)]
for _ in range(m):
    u, v = map(int, input().split())
    adj[u].append(v)
seen = set()
count = 0
for s in range(1, n + 1):
    if s in seen:
        continue
    count += 1
    stack = [s]
    seen.add(s)
    while stack:
        for y in adj[stack.pop()]:
            if y not in seen:
                seen.add(y)
                stack.append(y)
print(count)

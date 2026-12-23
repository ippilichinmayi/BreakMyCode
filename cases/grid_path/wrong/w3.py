# Bug: row and column limits are swapped, which breaks on non-square grids.
from collections import deque

n, m = map(int, input().split())
g = [input() for _ in range(n)]
dist = {(0, 0): 0}
q = deque([(0, 0)])
while q:
    r, c = q.popleft()
    for x, y in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
        if 0 <= x < m and 0 <= y < n and g[x][y] == "." and (x, y) not in dist:
            dist[(x, y)] = dist[(r, c)] + 1
            q.append((x, y))
print(dist.get((n - 1, m - 1), -1))

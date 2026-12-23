# Relax every pair of neighbouring cells until no distance changes.
n, m = map(int, input().split())
grid = [input() for _ in range(n)]
INF = 10**9
dist = [[INF] * m for _ in range(n)]
dist[0][0] = 0
changed = True
while changed:
    changed = False
    for r in range(n):
        for c in range(m):
            for x, y in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= x < n and 0 <= y < m and grid[r][c] == grid[x][y] == ".":
                    if dist[x][y] + 1 < dist[r][c]:
                        dist[r][c] = dist[x][y] + 1
                        changed = True
print(dist[-1][-1] if dist[-1][-1] < INF else -1)

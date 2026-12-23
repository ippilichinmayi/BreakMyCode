# Bug: only ever moves right or down.
n, m = map(int, input().split())
g = [input() for _ in range(n)]
INF = 10**9
dp = [[INF] * m for _ in range(n)]
dp[0][0] = 0
for r in range(n):
    for c in range(m):
        if g[r][c] == "#":
            continue
        if r and dp[r - 1][c] + 1 < dp[r][c]:
            dp[r][c] = dp[r - 1][c] + 1
        if c and dp[r][c - 1] + 1 < dp[r][c]:
            dp[r][c] = dp[r][c - 1] + 1
print(dp[-1][-1] if dp[-1][-1] < INF else -1)

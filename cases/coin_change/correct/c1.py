n, target = map(int, input().split())
coins = list(map(int, input().split()))
INF = 10**9
dp = [0] + [INF] * target
for t in range(1, target + 1):
    for c in coins:
        if c <= t:
            dp[t] = min(dp[t], dp[t - c] + 1)
print(dp[target] if dp[target] < INF else -1)

# Bug: uses the average load and ignores that packages stay in order.
n, d = map(int, input().split())
w = list(map(int, input().split()))
print(max(max(w), (sum(w) + d - 1) // d))

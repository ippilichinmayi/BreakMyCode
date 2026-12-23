# Bug: assumes every edge joins two different components.
n, m = map(int, input().split())
print(max(1, n - m))

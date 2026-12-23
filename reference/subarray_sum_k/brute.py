# Add up every subarray.
n, k = map(int, input().split())
a = list(map(int, input().split()))
print(sum(sum(a[i:j]) == k for i in range(n) for j in range(i + 1, n + 1)))

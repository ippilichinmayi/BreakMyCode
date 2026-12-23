# Scan to the right from every element.
n = int(input())
a = list(map(int, input().split()))
print(*[next((y for y in a[i + 1:] if y > a[i]), -1) for i in range(n)])

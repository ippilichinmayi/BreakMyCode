input()
a = list(map(int, input().split()))
print(max(sum(a[i:j]) for i in range(len(a)) for j in range(i + 1, len(a))))

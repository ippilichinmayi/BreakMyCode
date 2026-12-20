n=int(input())
a=list(map(int, input().split()))

best=0
cur=0

for x in range(n):
    cur+=a[x]
    cur=max(cur,0)
    best=max(cur,best)

print(best)

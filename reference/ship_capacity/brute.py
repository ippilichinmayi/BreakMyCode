# Try every way to split the packages into at most d groups.
n, d = map(int, input().split())
w = list(map(int, input().split()))


def best(i, days):
    if i == n:
        return 0
    if days == 0:
        return float("inf")
    return min(max(sum(w[i:j]), best(j, days - 1)) for j in range(i + 1, n + 1))


print(best(0, d))

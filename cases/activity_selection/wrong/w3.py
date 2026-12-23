# Bug: picks the shortest activities first.
n = int(input())
acts = [tuple(map(int, input().split())) for _ in range(n)]
acts.sort(key=lambda t: t[1] - t[0])
chosen = []
for s, e in acts:
    if all(e <= x or s >= y for x, y in chosen):
        chosen.append((s, e))
print(len(chosen))

# Give every vertex a label and spread the smaller label until nothing changes.
n, m = map(int, input().split())
edges = [tuple(map(int, input().split())) for _ in range(m)]
label = list(range(n + 1))
changed = True
while changed:
    changed = False
    for u, v in edges:
        if label[u] != label[v]:
            label[u] = label[v] = min(label[u], label[v])
            changed = True
print(len(set(label[1:])))

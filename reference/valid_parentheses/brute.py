# Check every substring.
s = input()


def valid(t):
    depth = 0
    for ch in t:
        depth += 1 if ch == "(" else -1
        if depth < 0:
            return False
    return depth == 0


n = len(s)
print(max(j - i for i in range(n + 1) for j in range(i, n + 1) if valid(s[i:j])))

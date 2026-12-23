# Bug: throws away the whole window when a letter repeats.
seen = set()
best = 0
for ch in input():
    if ch in seen:
        seen = set()
    seen.add(ch)
    best = max(best, len(seen))
print(best)

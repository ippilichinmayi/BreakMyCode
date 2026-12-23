# Bug: counts all matched pairs, even when they are not next to each other.
open_count = pairs = 0
for ch in input():
    if ch == "(":
        open_count += 1
    elif open_count:
        open_count -= 1
        pairs += 1
print(2 * pairs)

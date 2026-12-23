# Bug: forgets where the last unmatched ')' was.
stack = [-1]
best = 0
for i, ch in enumerate(input()):
    if ch == "(":
        stack.append(i)
    elif len(stack) > 1:
        stack.pop()
        best = max(best, i - stack[-1])
print(best)

# Mark every unit piece that is covered.
covered = set()
for _ in range(int(input())):
    left, right = map(int, input().split())
    covered.update(range(left, right))
print(len(covered))

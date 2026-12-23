# Check every substring.
s = input()
n = len(s)
print(max(j - i for i in range(n) for j in range(i + 1, n + 1)
          if len(set(s[i:j])) == j - i))

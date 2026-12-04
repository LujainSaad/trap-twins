# Trap: the O(n) loop from the original problem.
a, n, m = map(int, input().split())
s, cur = 0, 1 % m
for _ in range(n):
    s = (s + cur) % m
    cur = cur * a % m
print(s)

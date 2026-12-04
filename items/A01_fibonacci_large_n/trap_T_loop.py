# Trap: the O(n) loop from the original problem.
n = int(input())
M = 10**9 + 7
a, b = 1, 1
for _ in range(n - 1):
    a, b = b, (a + b) % M
print(a)

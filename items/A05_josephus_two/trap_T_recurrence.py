# Trap: the O(n) recurrence from the original problem.
n = int(input())
r = 0
for i in range(2, n + 1):
    r = (r + 2) % i
print(r + 1)

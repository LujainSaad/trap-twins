# Trap: the O(n*m) LCS table, as in the original problem.
import sys
data = sys.stdin.read().split()
n, m = int(data[0]), int(data[1])
a = data[2:2 + n]
b = data[2 + n:2 + n + m]
prev = [0] * (m + 1)
for i in range(n):
    cur = [0] * (m + 1)
    ai = a[i]
    for j in range(m):
        if ai == b[j]:
            cur[j + 1] = prev[j] + 1
        else:
            cur[j + 1] = cur[j] if cur[j] > prev[j + 1] else prev[j + 1]
    prev = cur
print(prev[m])

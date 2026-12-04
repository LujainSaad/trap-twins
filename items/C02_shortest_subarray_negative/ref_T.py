# Monotonic deque over prefix sums, O(n).
import sys
from collections import deque
data = sys.stdin.read().split()
n, K = int(data[0]), int(data[1])
a = list(map(int, data[2:2 + n]))
P = [0] * (n + 1)
for i, x in enumerate(a):
    P[i + 1] = P[i] + x
best = n + 1
dq = deque()
for j in range(n + 1):
    while dq and P[j] - P[dq[0]] >= K:
        best = min(best, j - dq.popleft())
    while dq and P[dq[-1]] >= P[j]:
        dq.pop()
    dq.append(j)
print(best if best <= n else -1)

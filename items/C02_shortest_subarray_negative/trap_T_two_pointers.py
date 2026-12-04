# Trap: two pointers, valid only for positive numbers.
import sys
data = sys.stdin.read().split()
n, K = int(data[0]), int(data[1])
a = list(map(int, data[2:2 + n]))
best = n + 1
s = 0
l = 0
for r in range(n):
    s += a[r]
    while l <= r and s >= K:
        best = min(best, r - l + 1)
        s -= a[l]
        l += 1
print(best if best <= n else -1)

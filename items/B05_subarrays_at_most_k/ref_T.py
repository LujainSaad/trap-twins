# Two pointers: all numbers are non-negative, O(n).
import sys
data = sys.stdin.read().split()
n, K = int(data[0]), int(data[1])
a = list(map(int, data[2:2 + n]))
count = 0
s = 0
l = 0
for r in range(n):
    s += a[r]
    while s > K:
        s -= a[l]
        l += 1
    count += r - l + 1
print(count)

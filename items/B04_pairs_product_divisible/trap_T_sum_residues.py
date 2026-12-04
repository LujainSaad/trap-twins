# Trap: the residue-pairing method for sums.
import sys
from collections import Counter
data = sys.stdin.read().split()
n, k = int(data[0]), int(data[1])
cnt = Counter(int(x) % k for x in data[2:2 + n])
total = 0
for r, c in cnt.items():
    s = (k - r) % k
    if r < s:
        total += c * cnt.get(s, 0)
    elif r == s:
        total += c * (c - 1) // 2
print(total)

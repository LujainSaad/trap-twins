# Group numbers by gcd(ai, k); k has at most 1344 divisors.
import sys
from collections import Counter
from math import gcd
data = sys.stdin.read().split()
n, k = int(data[0]), int(data[1])
cnt = Counter(gcd(int(x), k) for x in data[2:2 + n])
keys = list(cnt)
total = 0
for i, g1 in enumerate(keys):
    if g1 * g1 % k == 0:
        total += cnt[g1] * (cnt[g1] - 1) // 2
    for g2 in keys[i + 1:]:
        if g1 * g2 % k == 0:
            total += cnt[g1] * cnt[g2]
print(total)

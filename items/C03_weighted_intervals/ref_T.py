# Sort by end time; dp over prefixes with binary search, O(n log n).
import sys
from bisect import bisect_right
data = sys.stdin.read().split()
n = int(data[0])
iv = sorted((int(data[2 + 3 * i]), int(data[1 + 3 * i]), int(data[3 + 3 * i])) for i in range(n))
ends = [e for e, s, v in iv]
dp = [0] * (n + 1)
for i, (e, s, v) in enumerate(iv):
    j = bisect_right(ends, s, 0, i)
    dp[i + 1] = max(dp[i], dp[j] + v)
print(dp[n])

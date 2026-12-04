# Trap: DP over weight, as in the original problem.
import sys
data = sys.stdin.read().split()
n, W = int(data[0]), int(data[1])
dp = [0] * (W + 1)
for i in range(n):
    w, v = int(data[2 + 2 * i]), int(data[3 + 2 * i])
    if w > W:
        continue
    old = dp[:]
    for x in range(w, W + 1):
        t = old[x - w] + v
        if t > dp[x]:
            dp[x] = t
print(max(dp))

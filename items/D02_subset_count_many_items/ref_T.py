# DP over sums, O(n * S).
import sys
data = sys.stdin.read().split()
n, S = int(data[0]), int(data[1])
M = 10**9 + 7
dp = [1] + [0] * S
for x in map(int, data[2:2 + n]):
    for s in range(S, x - 1, -1):
        dp[s] = (dp[s] + dp[s - x]) % M
print(dp[S])

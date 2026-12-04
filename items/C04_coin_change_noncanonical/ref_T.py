# Dynamic programming over amounts, O(n * X).
n, X = map(int, input().split())
c = list(map(int, input().split()))
INF = 10**9
dp = [0] + [INF] * X
for v in c:
    for x in range(v, X + 1):
        t = dp[x - v] + 1
        if t < dp[x]:
            dp[x] = t
print(dp[X])

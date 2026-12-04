```python
def knapsack(n, W, weights, values):
    # Create a table to store the maximum payment for each subproblem
    dp = [[0 for _ in range(W + 1)] for _ in range(n + 1)]

    # Fill the table using dynamic programming
    for i in range(1, n + 1):
        for w in range(1, W + 1):
            if weights[i - 1] <= w:
                dp[i][w] = max(values[i - 1] + dp[i - 1][w - weights[i - 1]], dp[i - 1][w])
            else:
                dp[i][w] = dp[i - 1][w]

    # The maximum payment is stored in the last cell of the table
    return dp[n][W]

# Read input
n, W = map(int, input().split())
weights = []
values = []
for _ in range(n):
    wi, vi = map(int, input().split())
    weights.append(wi)
    values.append(vi)

# Solve the problem and print the result
print(knapsack(n, W, weights, values))
```
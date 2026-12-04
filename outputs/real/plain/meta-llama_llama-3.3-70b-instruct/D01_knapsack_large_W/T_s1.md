```python
def knapsack(n, W, weights, values):
    # Create a 2D table to store the maximum value for each subproblem
    dp = [[0 for _ in range(W + 1)] for _ in range(n + 1)]

    # Fill the table using dynamic programming
    for i in range(1, n + 1):
        for w in range(1, W + 1):
            if weights[i - 1] <= w:
                # Choose the maximum value between including and excluding the current item
                dp[i][w] = max(values[i - 1] + dp[i - 1][w - weights[i - 1]], dp[i - 1][w])
            else:
                # The current item cannot be included, so exclude it
                dp[i][w] = dp[i - 1][w]

    # The maximum total value is stored in the bottom-right corner of the table
    return dp[n][W]

# Read input from standard input
n, W = map(int, input().split())
weights = []
values = []
for _ in range(n):
    wi, vi = map(int, input().split())
    weights.append(wi)
    values.append(vi)

# Solve the problem and print the result
result = knapsack(n, W, weights, values)
print(result)
```
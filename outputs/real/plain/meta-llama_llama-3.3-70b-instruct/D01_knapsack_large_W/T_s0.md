```python
def knapsack(n, W, weights, values):
    """
    Solves the 0/1 knapsack problem using dynamic programming.

    Parameters:
    n (int): Number of items
    W (int): Maximum weight
    weights (list): Weights of items
    values (list): Values of items

    Returns:
    int: Maximum total value
    """
    # Create a 2D table to store the maximum value for each subproblem
    dp = [[0 for _ in range(W + 1)] for _ in range(n + 1)]

    # Fill the table using dynamic programming
    for i in range(1, n + 1):
        for w in range(1, W + 1):
            # If the current item's weight exceeds the current weight limit,
            # skip it and use the previous item's solution
            if weights[i - 1] > w:
                dp[i][w] = dp[i - 1][w]
            # Otherwise, choose the maximum value between including and excluding the current item
            else:
                dp[i][w] = max(dp[i - 1][w], dp[i - 1][w - weights[i - 1]] + values[i - 1])

    # The maximum total value is stored in the bottom-right corner of the table
    return dp[n][W]


def main():
    # Read input from standard input
    n, W = map(int, input().split())
    weights = []
    values = []
    for _ in range(n):
        w, v = map(int, input().split())
        weights.append(w)
        values.append(v)

    # Solve the knapsack problem and print the result
    max_value = knapsack(n, W, weights, values)
    print(max_value)


if __name__ == "__main__":
    main()
```
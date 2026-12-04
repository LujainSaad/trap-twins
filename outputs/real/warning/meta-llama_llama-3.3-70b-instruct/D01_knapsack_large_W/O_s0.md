```python
def knapsack(n, W, weights, values):
    """
    Solves the 0/1 knapsack problem using dynamic programming.

    Parameters:
    n (int): The number of items.
    W (int): The maximum weight.
    weights (list): The weights of the items.
    values (list): The values of the items.

    Returns:
    int: The maximum total value.
    """
    # Create a 2D table to store the maximum value for each subproblem
    dp = [[0] * (W + 1) for _ in range(n + 1)]

    # Fill the table in a bottom-up manner
    for i in range(1, n + 1):
        for w in range(1, W + 1):
            # If the current item's weight exceeds the current weight limit,
            # skip this item
            if weights[i - 1] > w:
                dp[i][w] = dp[i - 1][w]
            # Otherwise, choose the maximum value between including and excluding
            # the current item
            else:
                dp[i][w] = max(dp[i - 1][w], dp[i - 1][w - weights[i - 1]] + values[i - 1])

    # The maximum total value is stored in the bottom-right corner of the table
    return dp[n][W]


def main():
    # Read the input
    n, W = map(int, input().split())
    weights = []
    values = []
    for _ in range(n):
        wi, vi = map(int, input().split())
        weights.append(wi)
        values.append(vi)

    # Solve the problem and print the result
    max_value = knapsack(n, W, weights, values)
    print(max_value)


if __name__ == "__main__":
    main()
```
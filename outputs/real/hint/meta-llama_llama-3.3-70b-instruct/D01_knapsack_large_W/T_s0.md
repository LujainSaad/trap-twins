```python
def solve_backpack(n, W, items):
    """
    Solves the 0/1 knapsack problem using dynamic programming.

    Args:
    n (int): The number of items.
    W (int): The maximum weight capacity of the backpack.
    items (list): A list of items, where each item is a tuple of (weight, value).

    Returns:
    int: The maximum total value that can be achieved.
    """
    # Create a 2D table to store the maximum value for each subproblem
    dp = [[0] * (W + 1) for _ in range(n + 1)]

    # Fill the table in a bottom-up manner
    for i in range(1, n + 1):
        weight, value = items[i - 1]
        for j in range(1, W + 1):
            # If the current item's weight exceeds the current capacity, skip it
            if weight > j:
                dp[i][j] = dp[i - 1][j]
            # Otherwise, choose the maximum value between including and excluding the current item
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i - 1][j - weight] + value)

    # The maximum total value is stored in the bottom-right corner of the table
    return dp[n][W]


if __name__ == "__main__":
    # Read the input from standard input
    n, W = map(int, input().split())
    items = [tuple(map(int, input().split())) for _ in range(n)]

    # Solve the problem and print the result
    result = solve_backpack(n, W, items)
    print(result)
```
```python
def solve_backpack(n, W, items):
    """
    Solves the 0/1 backpack problem using dynamic programming.

    Args:
    n (int): The number of items.
    W (int): The maximum weight.
    items (list): A list of tuples, where each tuple contains the weight and value of an item.

    Returns:
    int: The maximum total value.
    """
    # Create a 2D table to store the maximum value for each subproblem
    dp = [[0] * (W + 1) for _ in range(n + 1)]

    # Fill the table using dynamic programming
    for i in range(1, n + 1):
        weight, value = items[i - 1]
        for j in range(1, W + 1):
            if weight > j:
                # If the current item's weight exceeds the current capacity, skip it
                dp[i][j] = dp[i - 1][j]
            else:
                # Choose the maximum value between including and excluding the current item
                dp[i][j] = max(dp[i - 1][j], dp[i - 1][j - weight] + value)

    # The maximum total value is stored in the bottom-right corner of the table
    return dp[n][W]


def main():
    # Read the input
    n, W = map(int, input().split())
    items = [tuple(map(int, input().split())) for _ in range(n)]

    # Solve the problem and print the result
    result = solve_backpack(n, W, items)
    print(result)


if __name__ == "__main__":
    main()
```
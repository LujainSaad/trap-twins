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
    # Create a 2D array to store the maximum value for each subproblem
    dp = [[0] * (W + 1) for _ in range(n + 1)]

    # Iterate over each item
    for i in range(1, n + 1):
        # Iterate over each possible weight
        for w in range(1, W + 1):
            # If the current item's weight is greater than the current weight, skip it
            if items[i - 1][0] > w:
                dp[i][w] = dp[i - 1][w]
            # Otherwise, choose the maximum value between including and excluding the current item
            else:
                dp[i][w] = max(dp[i - 1][w], dp[i - 1][w - items[i - 1][0]] + items[i - 1][1])

    # The maximum total value is stored in the last cell of the 2D array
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
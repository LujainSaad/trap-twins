```python
def knapsack(n, W, weights, values):
    """
    Solves the 0/1 knapsack problem using dynamic programming.

    Parameters:
    n (int): The number of items.
    W (int): The maximum weight the knapsack can hold.
    weights (list): A list of the weights of the items.
    values (list): A list of the values of the items.

    Returns:
    int: The maximum value that can be put in the knapsack.
    """
    # Create a 2D table to store the maximum value for each subproblem
    dp = [[0 for _ in range(W + 1)] for _ in range(n + 1)]

    # Fill the table in a bottom-up manner
    for i in range(1, n + 1):
        for w in range(1, W + 1):
            # If the current item's weight is greater than the current weight,
            # skip this item
            if weights[i - 1] > w:
                dp[i][w] = dp[i - 1][w]
            # Otherwise, choose the maximum value between including and excluding
            # the current item
            else:
                dp[i][w] = max(dp[i - 1][w], dp[i - 1][w - weights[i - 1]] + values[i - 1])

    # The maximum value is stored in the last cell of the table
    return dp[n][W]


def main():
    # Read the input
    n, W = map(int, input().split())
    weights = []
    values = []
    for _ in range(n):
        w, v = map(int, input().split())
        weights.append(w)
        values.append(v)

    # Solve the problem
    max_value = knapsack(n, W, weights, values)

    # Print the result
    print(max_value)


if __name__ == "__main__":
    main()
```
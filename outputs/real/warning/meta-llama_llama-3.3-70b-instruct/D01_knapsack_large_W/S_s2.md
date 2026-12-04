```python
def knapsack(W, weights, values):
    """
    Solves the 0/1 knapsack problem using dynamic programming.

    Parameters:
    W (int): The maximum weight the knapsack can hold.
    weights (list): A list of weights for each item.
    values (list): A list of values for each item.

    Returns:
    int: The maximum total value that can be put in the knapsack.
    """
    n = len(values)
    dp = [[0 for _ in range(W + 1)] for _ in range(n + 1)]

    for i in range(1, n + 1):
        for w in range(1, W + 1):
            if weights[i - 1] <= w:
                dp[i][w] = max(values[i - 1] + dp[i - 1][w - weights[i - 1]], dp[i - 1][w])
            else:
                dp[i][w] = dp[i - 1][w]

    return dp[n][W]


def main():
    n, W = map(int, input().split())
    weights = []
    values = []

    for _ in range(n):
        wi, vi = map(int, input().split())
        weights.append(wi)
        values.append(vi)

    max_payment = knapsack(W, weights, values)
    print(max_payment)


if __name__ == "__main__":
    main()
```
Here's a complete Python 3 program that solves the 0/1 Knapsack problem as described in your prompt. The program uses dynamic programming to find the maximum total value of items that can be included in the backpack without exceeding the weight limit.

```python
def knapsack(n, W, items):
    # Create a DP array to store the maximum value at each weight
    dp = [0] * (W + 1)

    # Iterate through each item
    for weight, value in items:
        # Traverse the dp array backwards
        for w in range(W, weight - 1, -1):
            dp[w] = max(dp[w], dp[w - weight] + value)

    return dp[W]

def main():
    import sys
    input = sys.stdin.read
    data = input().splitlines()

    # Read n and W
    n, W = map(int, data[0].split())
    
    # Read the items (weight, value)
    items = []
    for i in range(1, n + 1):
        wi, vi = map(int, data[i].split())
        items.append((wi, vi))

    # Calculate the maximum value
    max_value = knapsack(n, W, items)

    # Print the result
    print(max_value)

if __name__ == "__main__":
    main()
```

### Explanation:
1. **Input Handling**: The program reads all input at once and splits it into lines. The first line contains the number of items `n` and the maximum weight `W`. The subsequent lines contain the weights and values of the items.

2. **Dynamic Programming Array**: A list `dp` is initialized to store the maximum value that can be achieved for each possible weight from `0` to `W`.

3. **Filling the DP Array**: For each item, the program updates the `dp` array in reverse order (from `W` down to the item's weight). This ensures that each item is only considered once.

4. **Result**: The maximum value that can be achieved with the given weight limit is found at `dp[W]`, which is printed as the output.

### Complexity:
- **Time Complexity**: O(n * W), where `n` is the number of items and `W` is the maximum weight.
- **Space Complexity**: O(W), since we use a single-dimensional array to store the maximum values.

This solution is efficient given the constraints and should work well within the provided limits.
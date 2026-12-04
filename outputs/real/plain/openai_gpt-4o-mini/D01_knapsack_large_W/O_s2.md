Here's a complete Python program that solves the backpack problem using dynamic programming. The program reads input from standard input, processes the data to find the maximum total value of items that can be carried without exceeding the weight limit, and then prints the result.

```python
def knapsack(n, W, items):
    # Create a DP array to store the maximum value for each weight limit
    dp = [0] * (W + 1)

    # Process each item
    for weight, value in items:
        # Traverse the dp array backwards to avoid overwriting values
        for w in range(W, weight - 1, -1):
            dp[w] = max(dp[w], dp[w - weight] + value)

    return dp[W]

def main():
    import sys
    input = sys.stdin.read
    data = input().splitlines()

    # Read n and W
    n, W = map(int, data[0].split())
    
    # Read items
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
1. **Input Handling**: The program reads all input at once and splits it into lines. The first line contains `n` (number of items) and `W` (maximum weight capacity). The subsequent lines contain the weight and value of each item.

2. **Dynamic Programming Array**: A list `dp` is initialized to store the maximum value achievable for each weight from `0` to `W`. Initially, all values are set to `0`.

3. **Item Processing**: For each item, the program updates the `dp` array in reverse order (from `W` down to the item's weight). This ensures that each item is only considered once.

4. **Result Output**: Finally, the maximum value that can be achieved with the weight limit `W` is printed.

### Complexity:
- Time Complexity: O(n * W), where `n` is the number of items and `W` is the maximum weight capacity.
- Space Complexity: O(W) for the `dp` array. 

This approach efficiently computes the maximum value for the given constraints.
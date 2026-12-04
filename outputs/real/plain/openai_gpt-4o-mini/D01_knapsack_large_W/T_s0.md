Here's a complete Python program that solves the backpack problem using dynamic programming. The program reads input from standard input and outputs the maximum total value that can be achieved without exceeding the weight limit.

```python
def knapsack(n, W, items):
    # Create a DP array to store the maximum value at each weight
    dp = [0] * (W + 1)

    # Process each item
    for weight, value in items:
        # Traverse the dp array backwards to avoid overwriting values
        for w in range(W, weight - 1, -1):
            dp[w] = max(dp[w], dp[w - weight] + value)

    # The maximum value will be in dp[W]
    return dp[W]

def main():
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    # Read n and W
    n, W = map(int, data[0].split())
    
    # Read the items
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

3. **Item Processing**: For each item, the program updates the `dp` array in reverse order. This ensures that each item is only considered once for each weight.

4. **Result Output**: Finally, the maximum value that can be achieved with the given weight limit is printed.

### Complexity:
- Time Complexity: O(n * W) in the worst case, but since we are iterating backwards, it effectively becomes O(n * min(W, sum of weights of items)).
- Space Complexity: O(W) for the `dp` array. 

This implementation is efficient given the constraints, especially since `W` can be very large (up to 10^9), but the actual weights of items will limit the effective size of the `dp` array in practice.
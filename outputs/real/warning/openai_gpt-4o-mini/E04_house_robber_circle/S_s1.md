To solve the problem of maximizing the beauty from planting flowers in pots while adhering to the constraint that no two neighboring pots can be planted, we can utilize a dynamic programming approach. 

The idea is to maintain an array `dp` where `dp[i]` represents the maximum beauty that can be achieved using the first `i` pots. The decision at each pot `i` is whether to plant in pot `i` or not:

1. If we plant in pot `i`, we cannot plant in pot `i-1`, so the maximum beauty would be the beauty of pot `i` plus the maximum beauty from pots `1` to `i-2` (i.e., `dp[i-2] + b[i]`).
2. If we do not plant in pot `i`, the maximum beauty would simply be the maximum beauty from pots `1` to `i-1` (i.e., `dp[i-1]`).

Thus, the recurrence relation can be defined as:
- `dp[i] = max(dp[i-1], dp[i-2] + b[i])`

We also need to handle the base cases:
- `dp[0] = 0` (no pots, no beauty)
- `dp[1] = b[0]` (only one pot, take its beauty)

Given the constraints (up to 200,000 pots), we can optimize our space usage by only keeping track of the last two computed values instead of the entire `dp` array.

Here's the complete Python program implementing this logic:

```python
def max_beauty(n, b):
    if n == 0:
        return 0
    elif n == 1:
        return b[0]
    
    # Initialize the first two values
    prev2 = 0  # This is dp[i-2]
    prev1 = b[0]  # This is dp[i-1]
    
    for i in range(1, n):
        current = max(prev1, prev2 + b[i])
        prev2 = prev1
        prev1 = current
    
    return prev1

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().split()
    
    n = int(data[0])
    b = list(map(int, data[1:n+1]))
    
    result = max_beauty(n, b)
    print(result)
```

### Explanation of the Code:
1. **Function Definition**: The function `max_beauty` takes the number of pots `n` and a list `b` of beauty points.
2. **Base Cases**: It handles cases for `n = 0` and `n = 1` directly.
3. **Dynamic Programming Loop**: It iterates through the pots, updating the maximum beauty values using the previously computed values (`prev1` and `prev2`).
4. **Input Handling**: The program reads input from standard input, splits it into usable parts, and converts the beauty points into a list of integers.
5. **Output**: Finally, it prints the maximum beauty that can be achieved.

This solution runs in O(n) time and uses O(1) space, making it efficient for the given problem constraints.
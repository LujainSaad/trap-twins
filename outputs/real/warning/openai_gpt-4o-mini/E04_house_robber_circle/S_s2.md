To solve the problem of maximizing the total beauty from planting flowers in pots while adhering to the constraint that no two neighboring pots can be planted, we can use a dynamic programming approach. 

Here's a step-by-step breakdown of the solution:

1. **Understanding the Problem**: We need to choose pots such that the total beauty is maximized, but we cannot choose two adjacent pots. This creates a scenario where the choice of one pot affects the choices available for its neighbors.

2. **Dynamic Programming Approach**:
   - We can define a dynamic programming array `dp` where `dp[i]` represents the maximum beauty we can achieve using the first `i` pots.
   - The recurrence relation can be established as follows:
     - If we do not plant in pot `i`, the maximum beauty is `dp[i-1]`.
     - If we do plant in pot `i`, we add the beauty of pot `i` (`b[i-1]` since our list is 0-indexed) to the maximum beauty achievable from pots up to `i-2`, which is `dp[i-2]`.
     - Thus, the relation becomes:
       \[
       dp[i] = \max(dp[i-1], b[i-1] + dp[i-2])
       \]
   - The base cases are:
     - `dp[0] = 0` (no pots, no beauty)
     - `dp[1] = b[0]` (only one pot, take its beauty)

3. **Implementation**: We will iterate through the pots, filling up our `dp` array according to the above relation. Finally, the answer will be in `dp[n]`.

Here is the complete Python code implementing the above logic:

```python
def max_beauty(n, b):
    if n == 0:
        return 0
    if n == 1:
        return b[0]
    
    dp = [0] * (n + 1)
    dp[0] = 0
    dp[1] = b[0]
    
    for i in range(2, n + 1):
        dp[i] = max(dp[i - 1], b[i - 1] + dp[i - 2])
    
    return dp[n]

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().split()
    
    n = int(data[0])
    b = list(map(int, data[1:n + 1]))
    
    result = max_beauty(n, b)
    print(result)
```

### Explanation of the Code:
- We define the function `max_beauty` that takes the number of pots `n` and a list of beauties `b`.
- We handle edge cases for `n = 0` and `n = 1`.
- We initialize a `dp` array to store the maximum beauty values.
- We iterate from 2 to `n`, updating the `dp` array based on our recurrence relation.
- Finally, we read input, call the function, and print the result.

### Complexity:
- **Time Complexity**: O(n), since we are iterating through the pots once.
- **Space Complexity**: O(n) for the `dp` array. However, we could optimize this to O(1) by only keeping track of the last two values, but for clarity, we maintain the full array in this implementation.
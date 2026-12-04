To solve the problem of maximizing the beauty from planting flowers in pots while adhering to the constraint of not planting in neighboring pots, we can utilize a dynamic programming approach. The key idea is to maintain a running total of the maximum beauty that can be achieved up to each pot while deciding whether to include the current pot's beauty or not.

Here's a step-by-step breakdown of the approach:

1. **Dynamic Programming Array**: We'll maintain an array `dp` where `dp[i]` represents the maximum beauty obtainable from the first `i` pots.

2. **Recurrence Relation**:
   - If we decide to plant in pot `i`, we cannot plant in pot `i-1`, so the beauty would be `b[i] + dp[i-2]`.
   - If we decide not to plant in pot `i`, the maximum beauty would simply be `dp[i-1]`.
   - Therefore, the recurrence relation can be expressed as:
     \[
     dp[i] = \max(dp[i-1], b[i] + (dp[i-2] \text{ if } i > 1 \text{ else } 0))
     \]

3. **Base Cases**:
   - `dp[0] = 0` (no pots, no beauty)
   - `dp[1] = b[0]` (only one pot)

4. **Final Result**: The maximum beauty will be stored in `dp[n]`.

5. **Space Optimization**: Instead of maintaining an entire array, we can optimize space by keeping track of only the last two computed values since `dp[i]` only depends on `dp[i-1]` and `dp[i-2]`.

Here's the complete Python program implementing this logic:

```python
def max_flower_beauty(n, beauties):
    if n == 0:
        return 0
    elif n == 1:
        return beauties[0]
    
    # Initialize the first two dp values
    prev2 = 0  # This represents dp[i-2]
    prev1 = beauties[0]  # This represents dp[i-1]
    
    for i in range(1, n):
        current = max(prev1, beauties[i] + prev2)
        prev2 = prev1
        prev1 = current
    
    return prev1

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    n = int(data[0])
    beauties = list(map(int, data[1].split()))
    
    result = max_flower_beauty(n, beauties)
    print(result)
```

### Explanation of the Code:
- The function `max_flower_beauty` computes the maximum beauty using the dynamic programming approach described.
- We read the input directly from standard input, which is suitable for competitive programming environments.
- The results are printed directly to standard output.

### Complexity:
- **Time Complexity**: O(n), as we iterate through the list of beauties once.
- **Space Complexity**: O(1), since we only use a constant amount of space for the previous two values. 

This solution efficiently handles the constraints provided, ensuring optimal performance even for the upper limits of input size.
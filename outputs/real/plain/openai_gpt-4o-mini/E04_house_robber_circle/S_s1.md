To solve the problem of maximizing the total beauty from planting flowers in pots while adhering to the constraint of not planting in neighboring pots, we can use a dynamic programming approach.

Here's a step-by-step breakdown of the solution:

1. **Understanding the Problem**: We need to choose pots to plant flowers in such a way that we maximize the total beauty points, given that we cannot plant in two consecutive pots.

2. **Dynamic Programming Approach**:
   - We can define a dynamic programming array `dp` where `dp[i]` represents the maximum beauty we can achieve using the first `i` pots.
   - The recurrence relation can be established as follows:
     - If we do not plant in the `i-th` pot, the maximum beauty is `dp[i-1]`.
     - If we do plant in the `i-th` pot, we add the beauty of the `i-th` pot (`b[i-1]` since our list is 0-indexed) to the maximum beauty we can achieve from the first `i-2` pots, which is `dp[i-2]`.
     - Therefore, the relation becomes:
       ```
       dp[i] = max(dp[i-1], b[i-1] + (dp[i-2] if i > 1 else 0))
       ```

3. **Base Cases**:
   - `dp[0] = 0` (no pots, no beauty)
   - `dp[1] = b[0]` (only one pot, take its beauty)

4. **Final Result**: The answer will be found in `dp[n]`, where `n` is the total number of pots.

Now, let's implement this in Python:

```python
def max_beauty(n, beauties):
    if n == 0:
        return 0
    if n == 1:
        return beauties[0]
    
    dp = [0] * (n + 1)
    dp[1] = beauties[0]
    
    for i in range(2, n + 1):
        dp[i] = max(dp[i - 1], beauties[i - 1] + dp[i - 2])
    
    return dp[n]

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().split()
    
    n = int(data[0])
    beauties = list(map(int, data[1:n + 1]))
    
    result = max_beauty(n, beauties)
    print(result)
```

### Explanation of the Code:
- The function `max_beauty` computes the maximum beauty using dynamic programming.
- We read the input directly from standard input, which is suitable for competitive programming.
- The results are printed as specified.

### Complexity:
- **Time Complexity**: O(n), since we iterate through the pots once.
- **Space Complexity**: O(n) for the `dp` array. However, we can optimize this to O(1) by only keeping track of the last two values needed for the computation, but for clarity, we maintain the full `dp` array in this implementation.
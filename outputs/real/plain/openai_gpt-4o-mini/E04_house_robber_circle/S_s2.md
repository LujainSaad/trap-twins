To solve the problem of maximizing the total beauty from planting flowers in pots while adhering to the constraint of not planting in neighboring pots, we can use a dynamic programming approach. The idea is to maintain an array where each entry represents the maximum beauty that can be achieved up to that pot.

Here's a step-by-step breakdown of the approach:

1. **Dynamic Programming Array**: We'll create an array `dp` where `dp[i]` will store the maximum beauty obtainable from the first `i` pots.

2. **Base Cases**:
   - If there's only one pot, the maximum beauty is simply the beauty of that pot.
   - If there are two pots, the maximum beauty is the maximum of the beauties of the two pots.

3. **Recurrence Relation**: For pots beyond the second one, the maximum beauty can be calculated as:
   - `dp[i] = max(dp[i-1], dp[i-2] + b[i-1])`
   This means that for each pot `i`, we have two choices:
   - Do not plant in pot `i`, in which case the maximum beauty is the same as `dp[i-1]`.
   - Plant in pot `i`, in which case we add the beauty of pot `i` to the maximum beauty obtainable from pots up to `i-2` (since we can't plant in `i-1`).

4. **Final Result**: The answer will be found in `dp[n]`, which gives the maximum beauty obtainable from all `n` pots.

Here is the complete Python program implementing this logic:

```python
def max_beauty(n, beauties):
    if n == 0:
        return 0
    if n == 1:
        return beauties[0]
    
    # Create a dp array to store the maximum beauty up to each pot
    dp = [0] * (n + 1)
    dp[1] = beauties[0]  # Only one pot
    
    if n > 1:
        dp[2] = max(beauties[0], beauties[1])  # Max of the first two pots
    
    # Fill the dp array using the recurrence relation
    for i in range(3, n + 1):
        dp[i] = max(dp[i - 1], dp[i - 2] + beauties[i - 1])
    
    return dp[n]

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    n = int(data[0])
    beauties = list(map(int, data[1].split()))
    
    result = max_beauty(n, beauties)
    print(result)
```

### Explanation of the Code:
- The function `max_beauty` computes the maximum beauty using dynamic programming.
- We read the input directly from standard input, which is suitable for competitive programming.
- The results are printed out as specified.

### Complexity:
- **Time Complexity**: O(n), where n is the number of pots, since we iterate through the pots once.
- **Space Complexity**: O(n) for the `dp` array. However, we could optimize this to O(1) by only keeping track of the last two computed values if memory usage is a concern.
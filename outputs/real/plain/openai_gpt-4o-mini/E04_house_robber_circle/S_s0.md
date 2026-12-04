To solve the problem of maximizing the total beauty from planting flowers in pots while adhering to the constraint of not planting in neighboring pots, we can use a dynamic programming approach. The idea is to maintain an array where each entry represents the maximum beauty that can be achieved up to that pot.

Here’s a step-by-step breakdown of the solution:

1. **Understanding the Problem**: We can either choose to plant in the current pot or skip it. If we plant in the current pot, we cannot plant in the previous pot, so we add the beauty of the current pot to the maximum beauty achievable up to the pot before the previous one. If we skip the current pot, the maximum beauty is simply the maximum beauty up to the previous pot.

2. **Dynamic Programming Array**: We will maintain an array `dp` where `dp[i]` represents the maximum beauty obtainable from the first `i` pots. The recurrence relation will be:
   - `dp[i] = max(dp[i-1], b[i-1] + (dp[i-2] if i > 1 else 0))`
   - Here, `b[i-1]` is the beauty of the current pot (adjusted for 0-based indexing).

3. **Base Cases**:
   - If there are no pots (`n = 0`), the maximum beauty is `0`.
   - If there is one pot, the maximum beauty is simply the beauty of that pot.

4. **Space Optimization**: Instead of maintaining a full array for `dp`, we can just keep track of the last two values since each state only depends on the previous two states.

Here’s the complete Python program implementing the above logic:

```python
def max_beauty(n, beauties):
    if n == 0:
        return 0
    elif n == 1:
        return beauties[0]
    
    prev2 = 0  # This is dp[i-2]
    prev1 = beauties[0]  # This is dp[i-1]
    
    for i in range(1, n):
        current = max(prev1, beauties[i] + prev2)
        prev2 = prev1
        prev1 = current
    
    return prev1

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().split()
    
    n = int(data[0])
    beauties = list(map(int, data[1:n+1]))
    
    result = max_beauty(n, beauties)
    print(result)
```

### Explanation of the Code:
- The function `max_beauty` computes the maximum beauty using the dynamic programming approach described.
- We read the input directly from standard input, which is suitable for competitive programming environments.
- The results are printed as specified.

### Complexity:
- **Time Complexity**: O(n), where n is the number of pots. We iterate through the list of beauties once.
- **Space Complexity**: O(1), since we only use a constant amount of space for `prev1` and `prev2`. 

This approach efficiently computes the desired maximum beauty while adhering to the constraints of the problem.
To solve this problem, we need to maximize the total beauty points a gardener can achieve by planting flowers in pots such that no two adjacent pots are planted. The solution involves efficiently selecting pots to maximize the sum of beauty points while adhering to the constraint that no two consecutive pots are chosen.

### Approach
1. **Problem Analysis**: The problem is a classic example of the maximum subsequence sum problem with the constraint that no two elements in the subsequence can be adjacent. This is similar to the "House Robber" problem in dynamic programming.
2. **Dynamic Programming Insight**: We use dynamic programming to keep track of two values at each step:
   - `dp0`: The maximum beauty achievable up to the previous pot (not including the current pot).
   - `dp1`: The maximum beauty achievable up to the current pot.
3. **Iterative Update**: For each pot, we update these values:
   - The new `dp1` is the maximum of either including the current pot (which means adding its beauty to `dp0`) or excluding it (which means retaining `dp1`).
   - Then, we shift the values: `dp0` becomes the old `dp1`, and `dp1` becomes the newly computed value.
4. **Efficiency**: This approach runs in O(n) time with O(1) space complexity, making it efficient for large inputs (up to 200,000 pots).

### Solution Code
```python
n = int(input())
arr = list(map(int, input().split()))
dp0, dp1 = 0, 0
for x in arr:
    dp0, dp1 = dp1, max(dp1, dp0 + x)
print(dp1)
```

### Explanation
1. **Initialization**: We start with `dp0` and `dp1` set to 0, representing the maximum beauty achievable before processing any pots.
2. **Processing Each Pot**: For each pot in the sequence:
   - **Option 1**: Exclude the current pot. The maximum beauty remains `dp1`.
   - **Option 2**: Include the current pot. This means we add the current pot's beauty to `dp0` (the maximum beauty achievable up to the pot before the previous one, ensuring no adjacency).
   - **Update**: The new `dp1` is the maximum of the two options. Then, `dp0` is updated to the old `dp1` to move the window forward.
3. **Result**: After processing all pots, `dp1` holds the maximum beauty achievable under the given constraints.

This approach efficiently computes the solution by leveraging dynamic programming principles with minimal space usage, making it suitable for large input sizes.
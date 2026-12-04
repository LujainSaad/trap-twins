To solve this problem, we need to find the maximum sum of coins a thief can collect from a row of houses without taking coins from two adjacent houses. This is a classic dynamic programming problem often referred to as the "House Robber" problem.

### Approach
1. **Problem Analysis**: The thief cannot rob two adjacent houses. The goal is to maximize the sum of coins collected from non-adjacent houses.
2. **Dynamic Programming Insight**: For each house, the thief has two choices:
   - **Skip the current house**: The maximum sum remains the same as the sum obtained up to the previous house.
   - **Rob the current house**: The maximum sum is the sum obtained up to the house two steps back plus the current house's coins.
3. **Optimal Substructure**: The solution for the current house depends on the solutions of the previous two houses. We use two variables, `dp0` and `dp1`, to keep track of the maximum sums up to the previous house and the house before that, respectively.
4. **Efficiency**: The algorithm processes each house exactly once, resulting in an O(n) time complexity, which is optimal for the given constraints (n ≤ 2·10^5). The space complexity is O(1) since we only use two variables to store intermediate results.

### Solution Code
```python
def main():
    n = int(input().strip())
    a = list(map(int, input().split()))
    dp0, dp1 = 0, 0
    for x in a:
        dp0, dp1 = dp1, max(dp1, dp0 + x)
    print(dp1)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Initialization**: We start with `dp0` and `dp1` set to 0. These variables will store the maximum sums achievable up to the previous house and the house before that, respectively.
2. **Iteration**: For each house in the list:
   - **Update `dp0` and `dp1`**: `dp0` takes the value of `dp1` (the maximum sum up to the previous house), and `dp1` is updated to the maximum of:
     - The current `dp1` (skipping the current house).
     - The sum of `dp0` (the maximum sum up to two houses back) and the current house's coins (robbing the current house).
3. **Result**: After processing all houses, `dp1` holds the maximum sum of coins the thief can collect without triggering the alarm.

This approach efficiently computes the solution by leveraging dynamic programming principles, ensuring optimal performance even for large input sizes.
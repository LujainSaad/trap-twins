To solve this problem, we need to find the maximum sum of coins a thief can collect from a row of houses without triggering the alarm by robbing two adjacent houses. The solution involves using dynamic programming to efficiently compute the maximum sum by considering whether to include the current house or skip it based on the previous choices.

### Approach
1. **Problem Analysis**: The problem is a classic example of the "House Robber" problem, where the goal is to maximize the sum of non-adjacent elements in an array. The key constraint is that no two selected houses can be adjacent.
2. **Dynamic Programming Insight**: We use two variables, `dp0` and `dp1`, to keep track of the maximum sums up to the previous house and the house before that, respectively. For each house, the thief has two choices:
   - **Skip the current house**: The maximum sum remains the same as the sum up to the previous house (`dp1`).
   - **Rob the current house**: Add the current house's coins to the sum up to the house two steps back (`dp0 + current_coin`).
3. **Optimal Decision**: For each house, the maximum sum is the larger of the two choices above. This decision is updated iteratively as we move through the list of houses.
4. **Efficiency**: The algorithm processes each house in constant time, leading to an overall time complexity of O(n) and a space complexity of O(1), which is optimal for the given constraints.

### Solution Code
```python
def main():
    n = int(input().strip())
    a = list(map(int, input().split()))
    
    dp0, dp1 = 0, 0
    for coin in a:
        dp0, dp1 = dp1, max(dp1, dp0 + coin)
    
    print(dp1)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Initialization**: We start with `dp0` and `dp1` set to 0, representing the maximum sums before processing any houses.
2. **Iteration**: For each house in the list:
   - **Update `dp0` and `dp1`**: `dp0` is updated to the previous value of `dp1`, and `dp1` is updated to the maximum of either:
     - The previous maximum sum (`dp1`, indicating the current house is skipped).
     - The sum of the house two steps back plus the current house's coins (`dp0 + coin`, indicating the current house is robbed).
3. **Result**: After processing all houses, `dp1` holds the maximum sum achievable without robbing any adjacent houses, which is printed as the result.

This approach efficiently computes the solution in linear time with constant space, making it suitable for large input sizes as specified in the problem constraints.
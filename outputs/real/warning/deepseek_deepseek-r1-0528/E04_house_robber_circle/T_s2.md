To solve this problem, we need to find the maximum sum of coins a thief can collect from houses arranged in a circle without triggering the alarm, which rings if two adjacent houses are robbed. The challenge lies in the circular arrangement where the first and last houses are considered adjacent.

### Approach
1. **Problem Analysis**: The problem is a variation of the classic "House Robber" problem but with houses arranged in a circle. The key difference is that the first and last houses are adjacent, meaning we cannot rob both without triggering the alarm.
2. **Intuition**: To handle the circular arrangement, we can break the problem into two linear subproblems:
   - **Case 1**: Exclude the last house and solve the problem for houses from index 0 to n-2.
   - **Case 2**: Exclude the first house and solve the problem for houses from index 1 to n-1.
   The solution to the original problem is the maximum of these two cases.
3. **Algorithm Selection**: For each linear subproblem, we use dynamic programming:
   - **State Definition**: We maintain two variables, `dp0` and `dp1`, where `dp0` represents the maximum sum up to two houses back, and `dp1` represents the maximum sum up to the previous house.
   - **State Transition**: For each house, the thief can either skip it (taking the value from `dp1`) or rob it (adding the current house's coins to `dp0`). The new state is the maximum of these two choices.
4. **Complexity Analysis**: The algorithm processes each house in linear time for both cases, resulting in an overall time complexity of O(n). The space complexity is O(1) as we only use a few variables for dynamic programming.

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    arr = list(map(int, data[1:1+n]))
    
    if n == 1:
        print(arr[0])
    else:
        def rob_segment(l, r):
            dp0, dp1 = 0, 0
            for i in range(l, r + 1):
                dp0, dp1 = dp1, max(dp1, dp0 + arr[i])
            return dp1
        
        ans1 = rob_segment(0, n - 2)
        ans2 = rob_segment(1, n - 1)
        print(max(ans1, ans2))

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input consists of the number of houses `n` and a list of coins in each house.
2. **Base Case Handling**: If there's only one house, the solution is simply the coins in that house.
3. **Dynamic Programming Function**: The `rob_segment` function computes the maximum coins for a linear segment of houses using two variables to track the maximum sums without using extra space.
4. **Solving Subproblems**: The problem is split into two segments: one excluding the last house and another excluding the first house. The solution is the maximum value obtained from these two segments.
5. **Output**: The result is printed as the maximum value from the two subproblems.

This approach efficiently handles the circular arrangement by leveraging dynamic programming on linear segments, ensuring optimal performance even for large inputs.
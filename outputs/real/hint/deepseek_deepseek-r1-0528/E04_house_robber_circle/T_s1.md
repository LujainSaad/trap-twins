To solve this problem, we need to find the maximum sum of coins a thief can steal from houses arranged in a circle without triggering the alarm. The alarm is triggered if the thief steals from two adjacent houses. Since the houses are in a circle, the first and last houses are considered adjacent, which complicates the problem compared to a linear arrangement.

### Approach
1. **Problem Analysis**: The problem is a variation of the classic "House Robber" problem but with houses arranged in a circle. The key difference is that the first and last houses are adjacent, meaning the thief cannot steal from both without triggering the alarm.
2. **Insight**: To handle the circular arrangement, we can break the problem into two separate linear problems:
   - **Case 1**: Exclude the last house and solve the problem for houses from index 0 to n-2 (linear arrangement).
   - **Case 2**: Exclude the first house and solve the problem for houses from index 1 to n-1 (linear arrangement).
   The solution to the original problem is the maximum of these two cases.
3. **Dynamic Programming for Linear Case**: For each linear segment, we use dynamic programming to compute the maximum sum:
   - **State Definition**: `dp0` and `dp1` represent the maximum sums achievable up to the previous house and the current house, respectively.
   - **Transition**: For each house, the current maximum sum is either the sum from the previous house (`dp1`) or the sum from two houses back plus the current house's coins (`dp0 + current_house`).
4. **Edge Handling**: If there's only one house, the solution is simply the coins in that house.

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    a = list(map(int, data[1:1+n]))
    
    if n == 1:
        print(a[0])
        return
        
    def linear_rob(start, end):
        dp0, dp1 = 0, 0
        for i in range(start, end + 1):
            current = max(dp1, dp0 + a[i])
            dp0 = dp1
            dp1 = current
        return dp1
        
    case1 = linear_rob(0, n - 2)
    case2 = linear_rob(1, n - 1)
    print(max(case1, case2))

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read from standard input, where the first value is the number of houses `n`, followed by a list of integers representing the coins in each house.
2. **Edge Case Handling**: If there's only one house, the solution is straightforward—output the coins in that house.
3. **Linear Robber Helper Function**: The `linear_rob` function computes the maximum coins for a linear segment of houses from `start` to `end` (inclusive) using dynamic programming. It iterates through each house, updating `dp0` and `dp1` to keep track of the maximum sums achievable without adjacent thefts.
4. **Circular Case Handling**: The main problem is split into two linear segments:
   - **Case 1**: Houses from index 0 to n-2 (excluding the last house).
   - **Case 2**: Houses from index 1 to n-1 (excluding the first house).
5. **Result Calculation**: The maximum value from the two cases is printed as the solution, ensuring the thief avoids stealing from adjacent houses in the circular arrangement. This approach efficiently handles the circular constraint by leveraging dynamic programming on two linear segments.
To solve this problem, we need to find the maximum sum of coins a thief can steal from houses arranged in a circle without triggering the alarm, which rings if two adjacent houses are robbed. The challenge lies in handling the circular arrangement where the first and last houses are adjacent.

### Approach
1. **Problem Analysis**: The problem is a variation of the classic "House Robber" problem but with houses arranged in a circle. The key difference is that the first and last houses are adjacent, making the problem more complex than a linear arrangement.
2. **Insight**: The solution involves breaking the circular arrangement into two linear problems:
   - **Case 1**: Exclude the last house and solve the problem for houses from the first to the second-last house.
   - **Case 2**: Exclude the first house and solve the problem for houses from the second to the last house.
3. **Dynamic Programming**: For each linear segment, we use dynamic programming to compute the maximum sum without adjacent elements. The DP approach involves maintaining two variables:
   - `prev`: The maximum sum up to the previous house.
   - `curr`: The maximum sum up to the current house, which is the maximum of either including the current house plus the sum from two houses back or excluding it and taking the sum from the previous house.
4. **Combining Results**: The final result is the maximum value obtained from the two linear segments.

### Solution Code
```python
def main():
    n = int(input().strip())
    a = list(map(int, input().split()))
    
    if n == 1:
        print(a[0])
    else:
        p1, c1 = 0, 0
        for i in range(n - 1):
            p1, c1 = c1, max(c1, p1 + a[i])
            
        p2, c2 = 0, 0
        for i in range(1, n):
            p2, c2 = c2, max(c2, p2 + a[i])
            
        print(max(c1, c2))

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input consists of the number of houses `n` and a list `a` representing the coins in each house.
2. **Special Case Handling**: If there's only one house, the solution is simply the coins in that house.
3. **First Linear Segment (Excluding Last House)**:
   - Initialize `p1` and `c1` to 0.
   - Iterate from the first house to the second-last house, updating `p1` and `c1` such that `c1` stores the maximum sum up to the current house without adjacent elements.
4. **Second Linear Segment (Excluding First House)**:
   - Initialize `p2` and `c2` to 0.
   - Iterate from the second house to the last house, similarly updating `p2` and `c2`.
5. **Result Calculation**: The maximum value from the two segments (`c1` and `c2`) is printed as the result, representing the largest sum of coins the thief can steal without triggering the alarm.

This approach efficiently handles the circular arrangement by breaking it into two linear problems and leveraging dynamic programming to compute the solution in linear time, making it optimal for large inputs.
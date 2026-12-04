To solve this problem, we need to find the maximum number of coins a thief can steal from houses arranged in a circle without triggering the alarm, which rings if two adjacent houses are robbed. The challenge lies in handling the circular arrangement where the first and last houses are adjacent.

### Approach
1. **Problem Analysis**: The problem is a variation of the classic "House Robber" problem but with houses arranged in a circle. The key difference is that the first and last houses are adjacent, making the problem more complex. 
2. **Insight**: To handle the circular arrangement, we can break the problem into two linear subproblems:
   - **Case 1**: Exclude the last house and solve the problem for houses from the first to the second-last house.
   - **Case 2**: Exclude the first house and solve the problem for houses from the second to the last house.
   The solution to the original problem is the maximum of these two cases.
3. **Dynamic Programming**: For each linear subproblem, we use dynamic programming to compute the maximum coins without robbing adjacent houses. The DP approach involves maintaining two variables:
   - `prev`: The maximum coins obtained up to the house before the current one.
   - `curr`: The maximum coins obtained up to the current house.
   For each house, we update `curr` to be the maximum of either robbing the current house plus `prev` (from two houses back) or not robbing it (retaining `curr`).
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
    else:
        def rob_range(start, end):
            prev, curr = 0, 0
            for i in range(start, end):
                prev, curr = curr, max(curr, prev + a[i])
            return curr
        
        option1 = rob_range(0, n-1)
        option2 = rob_range(1, n)
        print(max(option1, option2))

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read from standard input, where the first value is the number of houses `n`, followed by a list of coins in each house.
2. **Edge Case Handling**: If there's only one house, the solution is straightforward—output the coins in that house.
3. **Linear Subproblems**: For more than one house, the problem is split into two linear subproblems:
   - **First Subproblem**: Rob houses from index `0` to `n-2` (excluding the last house).
   - **Second Subproblem**: Rob houses from index `1` to `n-1` (excluding the first house).
4. **Dynamic Programming Function**: The `rob_range` function computes the maximum coins for a linear array. It iterates through the specified range, updating `prev` and `curr` to track the maximum coins without adjacent robberies.
5. **Result Calculation**: The solution to the circular problem is the maximum value obtained from the two subproblems, printed as the result.

This approach efficiently handles the circular arrangement by leveraging dynamic programming on two linear segments, ensuring optimal performance with O(n) time complexity and O(1) space complexity per subproblem.
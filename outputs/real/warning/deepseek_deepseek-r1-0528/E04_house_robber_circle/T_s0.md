To solve this problem, we need to find the maximum sum of coins a thief can collect from houses arranged in a circle without triggering the alarm by robbing two adjacent houses. The challenge lies in the circular arrangement, where the first and last houses are neighbors. 

### Approach
1. **Problem Analysis**: The problem is a variation of the classic "House Robber" problem but with houses arranged in a circle. The key difference is that the first and last houses are adjacent, which complicates the solution because we cannot consider both simultaneously.
2. **Insight**: To handle the circular arrangement, we break the problem into two separate linear problems:
   - **Case 1**: Exclude the last house, solving the problem for houses from index 0 to n-2 (linear arrangement).
   - **Case 2**: Exclude the first house, solving the problem for houses from index 1 to n-1 (linear arrangement).
3. **Dynamic Programming for Linear Case**: For each linear segment, we use dynamic programming to compute the maximum coins without adjacent selections. The recurrence relation is:
   - `dp[i] = max(dp[i-1], dp[i-2] + coins[i])`
   - This can be optimized using two variables to track the previous two states, reducing space complexity to O(1).
4. **Special Case Handling**: If there's only one house, the answer is simply the coins in that house.
5. **Result Calculation**: The solution is the maximum value obtained from the two cases (excluding either the first or last house).

### Solution Code
```python
def main():
    n = int(input().strip())
    arr = list(map(int, input().split()))
    
    if n == 1:
        print(arr[0])
    else:
        def rob_segment(start, end):
            prev = 0
            curr = 0
            for i in range(start, end):
                prev, curr = curr, max(curr, prev + arr[i])
            return curr
        
        case1 = rob_segment(0, n-1)
        case2 = rob_segment(1, n)
        print(max(case1, case2))

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The number of houses `n` and the list of coins in each house are read from standard input.
2. **Special Case Handling**: If there's only one house, the solution is straightforward—output the coins in that house.
3. **Helper Function**: `rob_segment` computes the maximum coins for a linear segment of houses (from `start` to `end-1`). It uses two variables, `prev` and `curr`, to keep track of the maximum coins up to the previous two houses, updating them as it iterates through the segment.
4. **Two Cases**:
   - **Case 1**: Computes the maximum coins excluding the last house (houses 0 to n-2).
   - **Case 2**: Computes the maximum coins excluding the first house (houses 1 to n-1).
5. **Result**: The maximum value from the two cases is printed as the solution, ensuring no two adjacent houses (including the first and last in the circular arrangement) are selected.

This approach efficiently handles the circular constraint by breaking it into two linear problems, each solved in O(n) time with O(1) space, making it optimal for large inputs.
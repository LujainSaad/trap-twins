To solve this problem, we need to find the maximum sum of coins a thief can collect from a row of houses without triggering the alarm, which rings if two adjacent houses are robbed. This is a classic dynamic programming problem often referred to as the "House Robber" problem.

### Approach
1. **Problem Analysis**: The problem requires selecting a subset of houses such that no two adjacent houses are chosen, and the sum of their coins is maximized. The constraints specify that the number of houses can be as large as 200,000, necessitating an efficient O(n) solution.
2. **Dynamic Programming Insight**: The solution involves using dynamic programming where we maintain two variables to store the maximum sum up to the previous house and the house before that. For each house, the maximum sum is either:
   - The sum obtained by skipping the current house (which is the maximum sum up to the previous house), or
   - The sum obtained by taking the current house plus the maximum sum up to the house two steps back.
3. **Base Cases Handling**:
   - If there is only one house, the maximum sum is the coins in that house.
   - If there are two houses, the maximum sum is the larger of the two coins.
4. **Iterative Solution**: For each subsequent house, compute the maximum sum using the two previous values and update the variables accordingly.

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    a = list(map(int, data[1:1+n]))
    
    if n == 0:
        print(0)
        return
    if n == 1:
        print(a[0])
        return
        
    dp0 = a[0]
    dp1 = max(a[0], a[1])
    
    for i in range(2, n):
        current = max(dp1, dp0 + a[i])
        dp0 = dp1
        dp1 = current
        
    print(dp1)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read from standard input, where the first line is the number of houses `n`, and the second line contains the list of coins in each house.
2. **Base Cases**: 
   - If there are no houses (`n == 0`), the output is `0`.
   - If there is only one house (`n == 1`), the output is the coins in that house.
3. **Initialization**:
   - `dp0` stores the maximum sum for the first house.
   - `dp1` stores the maximum sum for the first two houses (the larger of the two coins).
4. **Iterative Calculation**:
   - For each subsequent house (from the third house onwards), the current maximum sum is computed as the maximum of:
     - The sum obtained by skipping the current house (`dp1`), or
     - The sum obtained by taking the current house plus the sum from two houses back (`dp0 + a[i]`).
   - The variables `dp0` and `dp1` are updated to move forward in the iteration.
5. **Output**: The final result stored in `dp1` is printed, representing the maximum coins that can be collected without triggering the alarm.

This approach efficiently computes the solution in O(n) time with O(1) additional space, making it optimal for large input sizes.
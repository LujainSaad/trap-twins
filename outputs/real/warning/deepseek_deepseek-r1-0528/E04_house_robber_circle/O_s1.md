To solve this problem, we need to find the maximum sum of coins a thief can collect from a row of houses without triggering the alarm, which rings if two adjacent houses are robbed. The solution involves dynamic programming to efficiently compute the maximum sum while adhering to the constraint that no two consecutive houses can be selected.

### Approach
1. **Problem Analysis**: The problem requires selecting a subset of houses such that no two selected houses are adjacent. The goal is to maximize the sum of coins from these houses. Given the constraints (n ≤ 2·10^5), a brute-force approach is infeasible, so we use dynamic programming for an optimal solution.
2. **Dynamic Programming Setup**: We use two variables, `dp0` and `dp1`, to keep track of the maximum sums:
   - `dp0` represents the maximum sum up to the previous house (i-1).
   - `dp1` represents the maximum sum up to the current house (i).
3. **Iteration and Update**: For each house, we compute the new maximum sum by considering two choices:
   - **Skip the current house**: The sum remains `dp1`.
   - **Take the current house**: Add the current house's coins to `dp0` (since we cannot take the previous house).
4. **Update Variables**: After computing the new maximum (`dp1`), we update `dp0` to the old `dp1` and `dp1` to the new maximum for the next iteration.
5. **Result Extraction**: After processing all houses, `dp1` holds the maximum sum achievable without triggering the alarm.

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
1. **Initialization**: We start with `dp0` and `dp1` set to 0, representing no houses processed yet.
2. **Processing Each House**: For each house in the list:
   - **Compute New Maximum**: The new maximum (`dp1`) is the larger of:
     - The current maximum (`dp1`), which skips the current house.
     - The sum of the previous maximum (`dp0`) and the current house's coins, which includes the current house but excludes the previous one.
   - **Update Variables**: `dp0` is updated to the old `dp1`, and `dp1` is updated to the newly computed maximum.
3. **Output Result**: After processing all houses, `dp1` contains the maximum sum of coins achievable without selecting any two adjacent houses.

This approach efficiently computes the solution in O(n) time with O(1) space complexity, making it suitable for large input sizes.
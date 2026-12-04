To solve this problem, we need to find the maximum sum of coins that can be collected from a row of houses such that no two adjacent houses are selected. This is a classic dynamic programming problem often referred to as the "House Robber" problem.

### Approach
1. **Problem Analysis**: The problem involves selecting a subset of houses from a list where no two selected houses are adjacent. The goal is to maximize the sum of coins from these selected houses.
2. **Dynamic Programming Setup**: We use dynamic programming to efficiently compute the maximum sum. The idea is to maintain two variables:
   - `dp0`: Represents the maximum sum achievable up to the house two positions before the current house.
   - `dp1`: Represents the maximum sum achievable up to the previous house.
3. **Iterative Update**: For each house starting from the second one, we compute the current maximum sum as the maximum of:
   - The sum obtained by including the current house (which means adding its coins to `dp0`).
   - The sum obtained by excluding the current house (which means retaining `dp1`).
4. **Update Variables**: After computing the current maximum, we update `dp0` and `dp1` to move the window forward.
5. **Edge Cases**: Handle cases where there are 0 or 1 houses separately for efficiency.

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    if n == 0:
        print(0)
        return
    a = list(map(int, data[1:1+n]))
    
    if n == 1:
        print(a[0])
        return
        
    dp0 = 0
    dp1 = a[0]
    for i in range(2, n+1):
        current = max(dp1, dp0 + a[i-1])
        dp0, dp1 = dp1, current
        
    print(dp1)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first value is the number of houses `n`, followed by the list of coins in each house.
2. **Edge Handling**: If there are no houses (`n == 0`), the output is 0. If there's only one house (`n == 1`), the output is the coins in that house.
3. **Dynamic Programming Initialization**: 
   - `dp0` is initialized to 0 (no houses considered).
   - `dp1` is initialized to the coins in the first house.
4. **Iteration**: For each subsequent house (from the second to the last), the current maximum sum is computed as the maximum of:
   - The sum if the current house is excluded (`dp1`).
   - The sum if the current house is included (`dp0 + coins in current house`).
5. **Updating Variables**: After each iteration, `dp0` is updated to the previous `dp1`, and `dp1` is updated to the current maximum sum.
6. **Output**: After processing all houses, `dp1` holds the maximum sum of coins achievable without selecting any two adjacent houses, which is printed as the result.

This approach efficiently computes the solution in O(n) time with O(1) additional space, making it optimal for large inputs.
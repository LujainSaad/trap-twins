To solve this problem, we need to find the maximum total beauty a gardener can achieve by planting flowers in pots such that no two adjacent pots are planted. The solution involves using dynamic programming to efficiently compute the maximum beauty without violating the adjacency constraint.

### Approach
1. **Problem Analysis**: The problem requires selecting a subset of pots where no two selected pots are adjacent. The goal is to maximize the sum of beauty values of the selected pots. Given the constraints (n up to 2·10^5), an efficient O(n) solution is necessary.
2. **Dynamic Programming Insight**: We use two variables, `dp0` and `dp1`, to keep track of the maximum beauty achievable up to the previous pot (`dp0`) and the current pot (`dp1`). For each pot, we decide whether to include it in the selection:
   - If we include the current pot, we add its beauty value to the maximum beauty achievable up to two pots before (`dp0`).
   - If we exclude the current pot, the maximum beauty remains the same as the previous pot (`dp1`).
3. **Update Mechanism**: For each pot, we update `dp0` and `dp1` such that `dp0` takes the value of `dp1` (previous maximum), and `dp1` is updated to the maximum of either including the current pot (`dp0 + current beauty`) or excluding it (`dp1`).

### Solution Code
```python
def main():
    n = int(input().strip())
    b = list(map(int, input().split()))
    
    dp0, dp1 = 0, 0
    for x in b:
        dp0, dp1 = dp1, max(dp1, dp0 + x)
        
    print(dp1)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Initialization**: We start with `dp0` and `dp1` set to 0. These variables will store the maximum beauty achievable up to the previous pot (`dp0`) and the current pot (`dp1`).
2. **Iteration**: For each pot in the list:
   - **Update Step**: `dp0` is set to the previous value of `dp1` (the maximum beauty up to the last pot). `dp1` is updated to the maximum of either:
     - The current `dp1` (excluding the current pot).
     - The sum of `dp0` (the maximum beauty up to two pots back) and the current pot's beauty value (including the current pot).
3. **Output**: After processing all pots, `dp1` holds the maximum total beauty achievable without planting in adjacent pots, which is printed as the result.

This approach efficiently computes the solution in O(n) time with O(1) space complexity, making it suitable for large input sizes.
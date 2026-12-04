To solve this problem, we need to maximize the total beauty obtained by planting flowers in pots such that no two adjacent pots are planted. The solution involves using dynamic programming to efficiently compute the maximum beauty by considering whether to include the current pot or not.

### Approach
1. **Problem Analysis**: The problem is a classic example of the maximum sum of non-adjacent elements. The gardener cannot plant flowers in two adjacent pots, so for each pot, we have two choices: either plant in the current pot and skip the previous one, or skip the current pot and consider the previous one.
2. **Dynamic Programming Setup**: We use two variables, `dp0` and `dp1`, to keep track of the maximum beauty up to the previous pot (`dp0`) and the current pot (`dp1`). This avoids the need for a full DP array, optimizing space complexity.
3. **Iteration**: For each pot in the list:
   - **Option 1**: Skip the current pot. The maximum beauty remains `dp1`.
   - **Option 2**: Plant in the current pot. The maximum beauty becomes `dp0 + current_pot_beauty` (since `dp0` is the maximum beauty up to the pot before the previous one).
   - Update `dp0` and `dp1` such that `dp0` takes the value of the old `dp1`, and `dp1` takes the maximum of the two options.
4. **Result Extraction**: After processing all pots, `dp1` holds the maximum beauty achievable.

### Solution Code
```python
def main():
    n = int(input().strip())
    arr = list(map(int, input().split()))
    
    dp0, dp1 = 0, 0
    for num in arr:
        dp0, dp1 = dp1, max(dp1, dp0 + num)
        
    print(dp1)

if __name__ == "__main__":
    main()
```

### Explanation
- **Initialization**: `dp0` and `dp1` start at 0, representing the maximum beauty with 0 pots considered.
- **Processing Each Pot**: For each pot's beauty value:
  - **Update `dp0` and `dp1`**: `dp0` is set to the previous `dp1` (the maximum beauty without the current pot). `dp1` is updated to the maximum of either:
    - The previous `dp1` (skipping the current pot).
    - The sum of the previous `dp0` and the current pot's beauty (planting in the current pot and including the maximum beauty from pots before the previous one).
- **Output**: After processing all pots, `dp1` contains the maximum beauty achievable without planting in any two adjacent pots.

This approach efficiently computes the solution in O(n) time with O(1) space complexity, making it suitable for large input sizes.
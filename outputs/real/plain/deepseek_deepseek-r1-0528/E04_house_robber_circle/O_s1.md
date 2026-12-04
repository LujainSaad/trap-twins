To solve this problem, we need to find the maximum sum of coins a thief can collect from a row of houses without triggering the alarm, which rings if two adjacent houses are robbed. The solution involves using dynamic programming to efficiently compute the optimal sum by considering whether to include or exclude each house in the sequence.

### Approach
1. **Problem Analysis**: The problem is a classic example of the "House Robber" problem, where the goal is to maximize the sum of non-adjacent elements in an array. The key insight is that for each house, the thief has two choices: either rob the current house and add its coins to the sum obtained from houses up to two positions back, or skip the current house and carry forward the sum obtained from houses up to the previous position.

2. **Dynamic Programming Setup**: We use a dynamic programming approach where:
   - `dp0` represents the maximum sum obtainable up to the first house.
   - `dp1` represents the maximum sum obtainable up to the second house, which is the maximum of the first two houses.
   - For each subsequent house (from the third house onwards), the current maximum sum is computed as the maximum of:
     - The sum obtained by skipping the current house (i.e., the value from the previous house, `dp1`).
     - The sum obtained by robbing the current house plus the sum obtained from houses up to two positions back (`dp0`).

3. **Efficiency**: The algorithm runs in O(n) time with O(1) space complexity, as it only requires storing the last two computed values at any point, making it efficient for large input sizes (up to 200,000 houses).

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
        dp0 = a[0]
        dp1 = max(a[0], a[1])
        for i in range(2, n):
            current = max(dp1, dp0 + a[i])
            dp0, dp1 = dp1, current
            
        print(dp1)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read from standard input, where the first value is the number of houses `n`, followed by a list of integers representing the coins in each house.
2. **Base Cases Handling**:
   - If there is only one house (`n == 1`), the output is simply the coins in that house.
   - For two houses (`n == 2`), the output is the maximum of the coins in the two houses.
3. **Dynamic Programming Loop**:
   - For each subsequent house (from index 2 onwards), the current maximum sum is computed by comparing:
     - The sum obtained by skipping the current house (which is the value from the previous house, `dp1`).
     - The sum obtained by robbing the current house plus the sum from houses up to two positions back (`dp0`).
   - The values `dp0` and `dp1` are updated iteratively to reflect the last two computed sums, ensuring optimal space usage.
4. **Output**: The final result, stored in `dp1` after processing all houses, is printed as the maximum coins the thief can collect without triggering the alarm.

This approach efficiently computes the solution by leveraging dynamic programming principles, ensuring optimal performance even for large input sizes.
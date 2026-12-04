To solve this problem, we need to determine the minimum number of stamps required to achieve an exact total value \( X \) using stamps of given denominations. The denominations are unique in that each denomination divides the next one, starting with \( s_1 = 1 \). This property ensures that a greedy algorithm can optimally solve the problem by always using the largest possible denomination first.

### Approach
1. **Problem Analysis**: The problem involves finding the smallest number of stamps such that their total value equals \( X \). The stamps are given in increasing order, with each stamp value dividing the next one. This divisibility property allows us to use a greedy approach where we always use the largest possible stamp first without exceeding the remaining value.
2. **Intuition**: Since each stamp value divides the next larger value, using as many of the largest possible stamps first will always lead to the optimal solution. This is because any remaining value after using the largest stamps can be broken down into smaller denominations without needing more stamps than necessary.
3. **Algorithm Selection**: The algorithm processes the stamp denominations from the largest to the smallest. For each denomination, it calculates how many stamps of that denomination can be used without exceeding the remaining value. The remaining value is then updated to the remainder after using these stamps, and the process repeats with the next smaller denomination.
4. **Complexity Analysis**: The algorithm processes each denomination exactly once, making the time complexity \( O(n) \), where \( n \) is the number of stamp denominations. Given that \( n \) is at most 10, this approach is efficient and handles the constraints effectively.

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    X = int(data[1])
    stamps = list(map(int, data[2:2+n]))
    
    total = 0
    rem = X
    for i in range(n-1, -1, -1):
        total += rem // stamps[i]
        rem = rem % stamps[i]
    
    print(total)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are \( n \) (number of stamp denominations) and \( X \) (target value). The next \( n \) values are the stamp denominations.
2. **Initialization**: `total` is initialized to 0 to keep track of the number of stamps used, and `rem` is set to \( X \) to represent the remaining value needed.
3. **Greedy Processing**: The algorithm iterates over the stamp denominations from the largest to the smallest. For each denomination, it calculates the maximum number of stamps that can be used without exceeding the remaining value. This count is added to `total`, and the remaining value is updated to the remainder after division.
4. **Output Result**: After processing all denominations, `total` contains the minimum number of stamps required to reach exactly \( X \), which is printed as the result.

This approach efficiently leverages the divisibility property of the stamp denominations to ensure optimality with minimal computational overhead.
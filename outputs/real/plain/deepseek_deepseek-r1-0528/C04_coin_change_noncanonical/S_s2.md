To solve this problem, we need to determine the minimum number of stamps required to form exactly a given value \( X \) using stamps of specified denominations. The denominations have the property that each denomination divides the next one, starting with 1. This property ensures that the greedy algorithm—where we use the largest denomination first—will always yield the optimal solution.

### Approach
1. **Problem Analysis**: The problem involves finding the minimal number of stamps to sum up exactly to \( X \). The stamps are provided in increasing order, and each stamp value divides the next one. This divisibility property implies that using the largest possible stamp first will always lead to the minimal number of stamps.
2. **Greedy Algorithm**: The solution involves processing the stamps from the largest denomination down to the smallest. For each denomination, we use as many stamps as possible without exceeding the remaining value. The remaining value is then updated to the remainder after division by the current denomination.
3. **Complexity Analysis**: The algorithm processes each stamp exactly once, making the time complexity \( O(n) \), where \( n \) is the number of stamp denominations. This is efficient given the constraints \( n \leq 10 \) and \( X \leq 10^5 \).

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    X = int(data[1])
    stamps = list(map(int, data[2:2+n]))
    
    total_stamps = 0
    rem = X
    for i in range(n-1, -1, -1):
        total_stamps += rem // stamps[i]
        rem = rem % stamps[i]
    
    print(total_stamps)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are \( n \) (number of stamp denominations) and \( X \) (target value). The subsequent values are the stamp denominations.
2. **Initialization**: `total_stamps` is initialized to 0 to keep track of the number of stamps used. `rem` is initialized to \( X \), representing the remaining value to be formed with stamps.
3. **Greedy Processing**: The loop processes each stamp denomination from the largest to the smallest. For each denomination, it calculates how many stamps can be used (using integer division) and adds this count to `total_stamps`. The remaining value is updated to the remainder after division by the current denomination.
4. **Output**: After processing all denominations, `total_stamps` holds the minimal number of stamps needed, which is printed as the result.

This approach efficiently leverages the divisibility property of the stamp denominations to ensure optimality with a straightforward greedy strategy, providing an optimal solution in linear time relative to the number of denominations.
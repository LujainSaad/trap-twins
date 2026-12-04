To solve this problem, we need to determine the minimum number of stamps required to achieve exactly a given total value \( X \) using stamps of specified denominations. The denominations are provided in increasing order, starting with 1, and each subsequent denomination is a multiple of the previous one. This property allows us to use a greedy algorithm to find the optimal solution efficiently.

### Approach
1. **Problem Analysis**: The problem involves finding the minimal number of stamps such that their total value equals \( X \). The denominations are structured such that each denomination divides the next one (i.e., \( s_i \) divides \( s_{i+1} \)). This divisibility condition ensures that a greedy approach—where we use the largest denominations first—will yield the optimal solution.
2. **Greedy Algorithm**: The algorithm processes denominations from largest to smallest. For each denomination, it calculates how many stamps of that denomination can be used without exceeding the remaining value. The remaining value is then updated to the remainder after using these stamps, and the process repeats with the next smaller denomination.
3. **Efficiency**: The algorithm runs in \( O(n) \) time, where \( n \) is the number of denominations. This is efficient given the constraints \( n \leq 10 \) and \( X \leq 10^5 \).

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    X = int(data[1])
    stamps = list(map(int, data[2:2+n]))
    
    stamps.reverse()
    
    total_stamps = 0
    remaining = X
    for s in stamps:
        if remaining == 0:
            break
        total_stamps += remaining // s
        remaining %= s
        
    print(total_stamps)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read from standard input, which includes the number of denominations \( n \), the target value \( X \), and the list of denominations.
2. **Reversing Denominations**: The list of denominations is reversed to process them from largest to smallest, leveraging the divisibility condition for optimality.
3. **Greedy Processing**: For each denomination, the algorithm calculates the maximum number of stamps that can be used without exceeding the remaining value. The remaining value is updated to the modulus result after division by the current denomination.
4. **Output Result**: The total number of stamps used is printed, which is the minimal number required to achieve the exact value \( X \).

This approach efficiently minimizes the number of stamps by always using the largest possible denominations first, which is optimal due to the divisibility property of the denominations. The solution handles all edge cases, including when the largest denomination exceeds \( X \) (simply skipped) and when the remainder is zero (early termination).
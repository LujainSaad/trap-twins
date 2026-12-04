To solve this problem, we need to determine the minimum number of stamps required to achieve exactly a given value \( X \) using stamps of specified denominations. The denominations are unique and satisfy the condition that each denomination divides the next one in the sequence, starting with \( s_1 = 1 \). 

### Approach
1. **Problem Analysis**: The problem involves finding the minimal number of stamps that sum up to exactly \( X \). The denominations provided are in increasing order, and each denomination is a multiple of the previous one. This property ensures that a greedy algorithm—where we use the largest denominations first—will yield the optimal solution. The greedy approach works because using as many of the largest denomination as possible reduces the remaining value that needs to be covered by smaller denominations, thus minimizing the total number of stamps used.

2. **Algorithm Selection**: The algorithm involves processing the denominations from the largest to the smallest. For each denomination, we calculate how many stamps of that denomination can be used without exceeding the remaining value of \( X \). This count is added to the total number of stamps, and the remaining value is updated to the modulus of \( X \) divided by the current denomination. This process repeats until all denominations are processed or \( X \) becomes zero.

3. **Complexity Analysis**: The algorithm processes each denomination exactly once. Given that \( n \) (the number of denominations) is at most 10 and \( X \) can be up to \( 10^5 \), the operations within each step (division and modulus) are constant time. Thus, the overall complexity is \( O(n) \), which is efficient for the given constraints.

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    X = int(data[1])
    arr = list(map(int, data[2:2+n]))
    
    total = 0
    for i in range(n-1, -1, -1):
        total += X // arr[i]
        X %= arr[i]
    
    print(total)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency. The first two values are \( n \) (number of denominations) and \( X \) (target value). The next \( n \) values are the denominations.
2. **Processing Denominations**: The denominations are processed from the largest to the smallest. For each denomination:
   - The number of stamps of the current denomination that fit into the remaining value \( X \) is calculated using integer division.
   - This count is added to the total number of stamps.
   - The remaining value \( X \) is updated to the remainder after division by the current denomination.
3. **Output Result**: After processing all denominations, the total number of stamps used is printed.

This approach efficiently minimizes the number of stamps by leveraging the divisibility property of the denominations, ensuring optimal performance even for the upper constraint limits.
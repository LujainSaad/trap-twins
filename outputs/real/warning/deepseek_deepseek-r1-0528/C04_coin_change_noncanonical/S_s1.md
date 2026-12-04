To solve this problem, we need to determine the minimum number of stamps required to form exactly the total value \( X \) using stamps of given denominations. The denominations have a specific property: each denomination divides the next one in the sequence, starting with \( s_1 = 1 \). This property allows us to use a greedy algorithm to find the optimal solution efficiently.

### Approach
1. **Problem Analysis**: The problem involves finding the smallest number of stamps that sum up to exactly \( X \). The denominations are given in increasing order, and each denomination divides the next one. This divisibility condition ensures that a greedy approach—where we always use the largest possible denomination first—will yield the optimal solution.
2. **Intuition**: By processing the denominations from largest to smallest, we can maximize the value contributed by each stamp, thus minimizing the total number of stamps used. For each denomination \( s \), we calculate how many times \( s \) fits into the remaining value \( X \) and reduce \( X \) by that multiple of \( s \).
3. **Algorithm Selection**: The algorithm involves:
   - Reading the input values \( n \) (number of denominations) and \( X \) (target value).
   - Reading the list of denominations and reversing it to process from largest to smallest.
   - Iterating through each denomination, adding the quotient of \( X \) divided by the denomination to the total stamp count, and updating \( X \) to the remainder of this division.
   - Stopping early if \( X \) becomes zero to avoid unnecessary iterations.
4. **Complexity Analysis**: The algorithm processes each denomination exactly once, making it \( O(n) \), where \( n \) is the number of denominations (up to 10). This is efficient given the constraints.

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    X = int(data[1])
    stamps = list(map(int, data[2:2+n]))
    
    stamps.reverse()
    total = 0
    for s in stamps:
        if X == 0:
            break
        if s <= X:
            total += X // s
            X %= s
    print(total)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are \( n \) (number of denominations) and \( X \) (target value). The next \( n \) values are the denominations.
2. **Reversing Denominations**: The list of denominations is reversed to process them from largest to smallest. This allows the greedy algorithm to use the largest denominations first, minimizing the number of stamps used.
3. **Greedy Processing**: For each denomination \( s \):
   - If \( X \) is zero, the loop breaks early as no more stamps are needed.
   - If \( s \) is less than or equal to the remaining \( X \), the algorithm calculates how many times \( s \) fits into \( X \) (using integer division) and adds this count to the total. The remaining value \( X \) is updated to the remainder of \( X \) divided by \( s \).
4. **Output Result**: The total number of stamps used is printed after processing all denominations or when \( X \) becomes zero.

This approach efficiently leverages the divisibility property of the denominations to ensure the solution is both optimal and computed in linear time.
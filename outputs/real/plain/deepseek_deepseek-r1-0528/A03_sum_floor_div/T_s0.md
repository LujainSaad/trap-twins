To solve this problem, we need to compute the sum of the floor division of a given integer \( n \) by each integer from 1 to \( n \). The challenge lies in efficiently calculating this sum for very large \( n \) (up to \( 10^{12} \)) without resorting to a brute-force approach, which would be computationally infeasible.

### Approach
1. **Problem Analysis**: The problem requires summing \( \text{floor}(n/i) \) for all \( i \) from 1 to \( n \). Directly computing each term for large \( n \) (e.g., \( 10^{12} \)) is impractical due to the high computational cost.
2. **Key Insight**: The function \( \text{floor}(n/i) \) remains constant over ranges of \( i \). For each starting index \( i \), we can determine the largest \( j \) such that \( \text{floor}(n/i) = \text{floor}(n/j) \) for all \( i \leq k \leq j \). This allows us to compute the sum over entire ranges of \( i \) values in constant time.
3. **Algorithm Selection**: 
   - Initialize the sum to 0.
   - Start with \( i = 1 \).
   - For each \( i \), compute \( q = \text{floor}(n/i) \).
   - Determine the largest \( j \) such that \( \text{floor}(n/j) = q \), which is \( j = \text{floor}(n/q) \).
   - Add \( q \times (j - i + 1) \) to the sum.
   - Set \( i = j + 1 \) and repeat until \( i \) exceeds \( n \).
4. **Complexity Analysis**: The algorithm processes ranges of \( i \) values in chunks, reducing the number of iterations from \( O(n) \) to \( O(\sqrt{n}) \), which is efficient for large \( n \).

### Solution Code
```python
def main():
    n = int(input().strip())
    total = 0
    i = 1
    while i <= n:
        q = n // i
        j = n // q
        total += q * (j - i + 1)
        i = j + 1
    print(total)

if __name__ == '__main__':
    main()
```

### Explanation
1. **Reading Input**: The integer \( n \) is read from standard input.
2. **Initialization**: The total sum is initialized to 0, and the starting index \( i \) is set to 1.
3. **Loop Through Ranges**:
   - For each current \( i \), compute \( q = \text{floor}(n/i) \).
   - Determine the largest \( j \) such that \( \text{floor}(n/k) = q \) for all \( k \) in \( [i, j] \). This \( j \) is given by \( \text{floor}(n/q) \).
   - Add the product of \( q \) and the count of numbers in \( [i, j] \) (i.e., \( j - i + 1 \)) to the total sum.
   - Update \( i \) to \( j + 1 \) to skip the processed range.
4. **Output Result**: After processing all ranges, the total sum is printed.

This approach efficiently computes the sum by leveraging mathematical insights to minimize the number of iterations, making it suitable for very large values of \( n \).
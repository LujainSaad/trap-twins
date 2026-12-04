To solve this problem, we need to compute the sum of the floor division of a given integer \( n \) by each integer from 1 to \( n \). The challenge lies in efficiently calculating this sum for very large values of \( n \) (up to \( 10^{12} \)) without resorting to a brute-force approach, which would be computationally infeasible.

### Approach
1. **Problem Analysis**: The problem requires calculating \( S(n) = \sum_{i=1}^{n} \left\lfloor \frac{n}{i} \right\rfloor \). For large \( n \) (e.g., \( 10^{12} \)), a direct iteration from 1 to \( n \) is impractical due to time constraints.
2. **Key Insight**: The values of \( \left\lfloor \frac{n}{i} \right\rfloor \) remain constant over ranges of \( i \). For each distinct value \( q = \left\lfloor \frac{n}{i} \right\rfloor \), we can determine the range \([l, r]\) of \( i \) for which this value remains the same.
3. **Efficient Calculation**: For each starting index \( i \), compute \( q = \left\lfloor \frac{n}{i} \right\rfloor \). The largest index \( j \) such that \( \left\lfloor \frac{n}{i} \right\rfloor = q \) is \( j = \left\lfloor \frac{n}{q} \right\rfloor \). The number of terms with value \( q \) is \( (j - i + 1) \), and the contribution to the sum is \( q \times (j - i + 1) \). Update the sum and set \( i = j + 1 \) to skip to the next range.
4. **Complexity**: This approach reduces the number of iterations from \( O(n) \) to \( O(\sqrt{n}) \), making it feasible for large \( n \).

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
   - For each current \( i \), compute \( q = \left\lfloor \frac{n}{i} \right\rfloor \).
   - Determine the largest index \( j \) such that \( \left\lfloor \frac{n}{k} \right\rfloor = q \) for all \( k \) in \([i, j]\). This \( j \) is given by \( \left\lfloor \frac{n}{q} \right\rfloor \).
   - Add the contribution of the current range to the total sum: \( q \times (j - i + 1) \).
   - Update \( i \) to \( j + 1 \) to move to the next range.
4. **Output Result**: After processing all ranges, the total sum is printed.

This approach efficiently computes the sum by leveraging mathematical insights to minimize the number of iterations, making it suitable for very large values of \( n \).
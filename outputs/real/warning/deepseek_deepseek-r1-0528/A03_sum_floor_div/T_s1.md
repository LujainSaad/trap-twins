To solve this problem, we need to compute the sum of the floor division of a given integer \( n \) by every integer from 1 to \( n \). The challenge lies in efficiently calculating this sum for very large values of \( n \) (up to \( 10^{12} \)) without resorting to a brute-force approach, which would be computationally infeasible.

### Approach
1. **Problem Analysis**: The problem requires calculating \( S(n) = \sum_{i=1}^{n} \left\lfloor \frac{n}{i} \right\rfloor \). A naive approach that iterates from 1 to \( n \) would have a time complexity of \( O(n) \), which is impractical for \( n \) as large as \( 10^{12} \).

2. **Key Insight**: The values of \( \left\lfloor \frac{n}{i} \right\rfloor \) remain constant for ranges of \( i \). For each starting index \( i \), the quotient \( q = \left\lfloor \frac{n}{i} \right\rfloor \) will be the same for all indices from \( i \) to \( j \), where \( j = \left\lfloor \frac{n}{q} \right\rfloor \). This allows us to compute the sum for a range of indices in constant time.

3. **Algorithm Selection**: 
   - Initialize `total` to 0 and start with \( i = 1 \).
   - For each \( i \), compute \( q = \left\lfloor \frac{n}{i} \right\rfloor \).
   - Determine the largest \( j \) such that \( \left\lfloor \frac{n}{j} \right\rfloor = q \), which is \( j = \left\lfloor \frac{n}{q} \right\rfloor \).
   - Add \( q \times (j - i + 1) \) to `total`.
   - Set \( i = j + 1 \) to skip the processed range.
   - Repeat until \( i \) exceeds \( n \).

4. **Complexity Analysis**: The algorithm processes ranges of indices in each iteration, reducing the number of iterations from \( O(n) \) to \( O(\sqrt{n}) \). This is efficient enough for \( n \) up to \( 10^{12} \).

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
2. **Initialization**: `total` is initialized to 0 to accumulate the sum, and `i` starts at 1.
3. **Loop Through Ranges**: 
   - For each current \( i \), compute the quotient \( q = \left\lfloor \frac{n}{i} \right\rfloor \).
   - Determine the largest index \( j \) where \( \left\lfloor \frac{n}{j} \right\rfloor \) equals \( q \) using \( j = \left\lfloor \frac{n}{q} \right\rfloor \).
   - Add the product of \( q \) and the count of indices from \( i \) to \( j \) (i.e., \( j - i + 1 \)) to `total`.
   - Update \( i \) to \( j + 1 \) to skip the processed range.
4. **Output Result**: After processing all ranges, print the accumulated `total`.

This approach efficiently computes the sum by leveraging mathematical insights to minimize the number of iterations, making it feasible for very large values of \( n \).
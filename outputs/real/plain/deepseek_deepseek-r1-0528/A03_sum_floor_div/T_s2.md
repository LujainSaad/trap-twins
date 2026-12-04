
To solve this problem, we need to compute the sum of the floor division of a given integer \( n \) by each integer from 1 to \( n \). The challenge lies in efficiently calculating this sum for very large values of \( n \) (up to \( 10^{12} \)) without resorting to a brute-force approach, which would be computationally infeasible.

### Approach
1. **Problem Analysis**: The problem requires calculating \( S(n) = \sum_{i=1}^{n} \left\lfloor \frac{n}{i} \right\rfloor \). A naive approach of iterating from 1 to \( n \) and summing the floor divisions would have a time complexity of \( O(n) \), which is impractical for \( n = 10^{12} \).

2. **Key Insight**: The values of \( \left\lfloor \frac{n}{i} \right\rfloor \) remain constant for ranges of \( i \). For each starting index \( i \), the quotient \( q = \left\lfloor \frac{n}{i} \right\rfloor \) will be the same for all indices from \( i \) to \( j \), where \( j = \left\lfloor \frac{n}{q} \right\rfloor \). This allows us to compute the sum for a range of indices in constant time.

3. **Algorithm Selection**: 
   - Initialize `total` to 0.
   - Start with \( i = 1 \).
   - For each \( i \), compute \( q = \left\lfloor \frac{n}{i} \right\rfloor \).
   - Determine the largest \( j \) such that \( \left\lfloor \frac{n}{j} \right\rfloor = q \), which is \( j = \left\lfloor \frac{n}{q} \right\rfloor \).
   - Add \( q \times (j - i + 1) \) to `total`.
   - Set \( i = j + 1 \) and repeat until \( i \) exceeds \( n \).

4. **Complexity Analysis**: The number of distinct values of \( q \) is approximately \( O(\sqrt{n}) \), making the algorithm efficient with a time complexity of \( O(\sqrt{n}) \).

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
1. **Reading Input**: The program reads the integer \( n \) from standard input.
2. **Initialization**: `total` is initialized to 0 to accumulate the sum, and `i` starts at 1.
3. **Loop Through Ranges**: 
   - For each current `i`, compute the quotient \( q = \left\lfloor \frac{n}{i} \right\rfloor \).
   - Determine the largest index `j` such that \( \left\lfloor \frac{n}{j} \right\rfloor = q \) by setting \( j = \left\lfloor \frac{n}{q} \right\rfloor \).
   - Add the contribution of the current range \( [i, j] \) to `total` as \( q \times (j - i + 1) \).
   - Update `i` to \( j + 1 \) to skip the processed range.
4. **Output Result**: After processing all ranges, print the accumulated `total`.

This approach efficiently computes the sum by leveraging mathematical insights to avoid unnecessary computations, making it feasible for very large values of \( n \).
To solve this problem, we need to compute the sum of the floor division of a given integer \( n \) by every integer from 1 to \( n \). The straightforward approach of iterating from 1 to \( n \) and summing \( \lfloor n/i \rfloor \) for each \( i \) would work for smaller values of \( n \). However, for \( n \) up to \( 10^6 \), we can optimize the solution by leveraging mathematical insights to reduce the number of computations.

### Approach
1. **Problem Analysis**: The problem requires calculating the sum \( S(n) = \sum_{i=1}^{n} \lfloor n/i \rfloor \). For large \( n \) (up to \( 10^6 \)), a brute-force approach with \( O(n) \) complexity is feasible but can be optimized further.
2. **Key Insight**: The values of \( \lfloor n/i \rfloor \) remain constant for ranges of \( i \). For each quotient \( q = \lfloor n/i \rfloor \), the largest \( j \) such that \( \lfloor n/j \rfloor = q \) is \( j = \lfloor n/q \rfloor \). This allows us to compute the sum over a range of indices \( i \) to \( j \) in constant time.
3. **Algorithm Selection**: Instead of processing each \( i \) individually, we process ranges of \( i \) where \( \lfloor n/i \rfloor \) is the same. For each starting index \( i \), we compute the quotient \( q \) and the largest index \( j \) for which the quotient remains \( q \). The sum for the range \( [i, j] \) is \( q \times (j - i + 1) \). We then set \( i \) to \( j + 1 \) and repeat until \( i \) exceeds \( n \).
4. **Complexity Analysis**: This approach reduces the time complexity from \( O(n) \) to \( O(\sqrt{n}) \) because the number of distinct values of \( \lfloor n/i \rfloor \) is approximately \( 2\sqrt{n} \).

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
2. **Initialization**: The variable `total` is initialized to 0 to accumulate the sum, and `i` starts at 1.
3. **Processing Ranges**:
   - For each starting index `i`, compute the quotient \( q = \lfloor n/i \rfloor \).
   - Determine the largest index `j` such that \( \lfloor n/j \rfloor = q \) by \( j = \lfloor n/q \rfloor \).
   - Add the contribution of the range \( [i, j] \) to `total` as \( q \times (j - i + 1) \).
   - Update `i` to \( j + 1 \) to skip the processed range.
4. **Termination**: The loop terminates when `i` exceeds \( n \).
5. **Output**: The accumulated sum `total` is printed.

This approach efficiently computes the desired sum by minimizing the number of iterations through mathematical insights, making it suitable for large values of \( n \).
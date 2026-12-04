
To solve this problem, we need to compute the sum of the floor division of a given integer \( n \) by each integer from 1 to \( n \). The straightforward approach of iterating from 1 to \( n \) and summing \( \lfloor n/i \rfloor \) for each \( i \) would be inefficient for large \( n \) (up to \( 10^6 \)) due to its linear time complexity. Instead, we use a more efficient method that leverages mathematical insights to reduce the number of computations.

### Approach
1. **Problem Analysis**: The problem requires calculating the sum \( S(n) = \sum_{i=1}^{n} \lfloor n/i \rfloor \). Direct computation for each \( i \) from 1 to \( n \) would take \( O(n) \) time, which is feasible for \( n = 10^6 \) but can be optimized further.
2. **Key Insight**: For many values of \( i \), the quotient \( \lfloor n/i \rfloor \) remains constant. Instead of processing each \( i \) individually, we can group values of \( i \) that yield the same quotient and compute their contributions in bulk.
3. **Algorithm Selection**: 
   - Initialize `total` to 0.
   - Start with \( i = 1 \).
   - For each \( i \), compute the quotient \( q = \lfloor n/i \rfloor \).
   - Determine the largest \( j \) such that \( \lfloor n/j \rfloor = q \). This \( j \) is given by \( \lfloor n/q \rfloor \).
   - Add \( q \times (j - i + 1) \) to `total`, representing the sum of quotients for \( i \) through \( j \).
   - Set \( i = j + 1 \) to skip to the next group.
4. **Complexity Analysis**: This approach reduces the time complexity to \( O(\sqrt{n}) \) because the number of distinct values of \( \lfloor n/i \rfloor \) is approximately \( 2\sqrt{n} \).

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

if __name__ == "__main__":
    main()
```

### Explanation
- **Reading Input**: The program reads the integer \( n \) from standard input.
- **Initialization**: `total` is initialized to 0 to accumulate the sum, and `i` starts at 1.
- **Loop Through Groups**: 
  - For each starting \( i \), compute the quotient \( q = \lfloor n/i \rfloor \).
  - Find the largest \( j \) such that \( \lfloor n/j \rfloor = q \) using \( j = \lfloor n/q \rfloor \).
  - Add the contribution of the current group, \( q \times (j - i + 1) \), to `total`.
  - Update \( i \) to \( j + 1 \) to move to the next group.
- **Output Result**: After processing all groups, the accumulated `total` is printed.

This approach efficiently computes the sum by leveraging mathematical grouping, significantly reducing the number of iterations needed compared to a brute-force method. The solution handles the upper constraint \( n = 10^6 \) efficiently within acceptable time limits.
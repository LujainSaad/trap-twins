To solve this problem, we need to compute the sum of the floor divisions of a given integer \( n \) by every integer from 1 to \( n \). The straightforward approach of iterating from 1 to \( n \) and summing \( \lfloor n/i \rfloor \) would work for smaller values of \( n \), but becomes inefficient for \( n \) up to \( 10^6 \). Instead, we use a more efficient method that leverages the observation that the sequence of values \( \lfloor n/i \rfloor \) is non-increasing and has at most \( 2\sqrt{n} \) distinct values. This allows us to group indices \( i \) that yield the same quotient and compute their contributions in bulk, significantly reducing the number of iterations.

### Approach
1. **Problem Analysis**: The task is to compute \( S(n) = \sum_{i=1}^{n} \lfloor n/i \rfloor \). For large \( n \) (up to \( 10^6 \)), a naive \( O(n) \) approach might be borderline in Python. However, we can optimize by recognizing that the quotient \( \lfloor n/i \rfloor \) remains constant over ranges of \( i \).
2. **Key Insight**: For each starting index \( i \), the quotient \( q = \lfloor n/i \rfloor \) will be the same for all indices from \( i \) to \( j = \lfloor n/q \rfloor \). The number of indices in this range is \( j - i + 1 \), and their contribution to the sum is \( q \times (j - i + 1) \).
3. **Algorithm**: 
   - Initialize the sum \( s \) to 0.
   - Start with \( i = 1 \).
   - While \( i \leq n \):
     - Compute \( q = \lfloor n/i \rfloor \).
     - Determine \( j = \lfloor n/q \rfloor \), the largest index where \( \lfloor n/i \rfloor \) remains \( q \).
     - Add \( q \times (j - i + 1) \) to \( s \).
     - Set \( i = j + 1 \) to skip to the next range.
4. **Complexity**: This approach runs in \( O(\sqrt{n}) \) time because the number of distinct values of \( q \) is approximately \( 2\sqrt{n} \).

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
1. **Reading Input**: The integer \( n \) is read from standard input.
2. **Initialization**: The variable `total` is initialized to 0 to accumulate the sum, and `i` starts at 1.
3. **Loop Through Ranges**: 
   - For each starting index `i`, compute the quotient \( q = \lfloor n/i \rfloor \).
   - Determine the largest index `j` such that \( \lfloor n/j \rfloor = q \). This is done by \( j = \lfloor n/q \rfloor \).
   - The number of indices from `i` to `j` is \( j - i + 1 \), and their contribution to the sum is \( q \times (j - i + 1) \).
   - Update `i` to \( j + 1 \) to move to the next range.
4. **Output Result**: After processing all ranges, print the accumulated sum `total`.

This approach efficiently computes the sum by minimizing the number of iterations through smart grouping of indices, making it suitable for large values of \( n \) up to \( 10^6 \).
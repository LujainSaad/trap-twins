To solve this problem, we need to compute the sum of the floor division of a given integer \( n \) by every integer from 1 to \( n \). The straightforward approach of iterating from 1 to \( n \) and summing \( \lfloor n/i \rfloor \) would be inefficient for large \( n \) (up to \( 10^6 \)) due to its \( O(n) \) time complexity. Instead, we leverage mathematical insights to optimize the solution to \( O(\sqrt{n}) \) time complexity.

### Approach
1. **Problem Analysis**: The sum \( S(n) = \sum_{i=1}^{n} \lfloor n/i \rfloor \) involves terms where \( \lfloor n/i \rfloor \) remains constant over ranges of \( i \). For each starting index \( i \), the value \( q = \lfloor n/i \rfloor \) repeats for all indices from \( i \) to \( j \), where \( j = \lfloor n/q \rfloor \). This allows us to compute the contribution of these indices in bulk.
2. **Key Insight**: For each \( i \), compute \( q = \lfloor n/i \rfloor \). The largest \( j \) such that \( \lfloor n/j \rfloor = q \) is \( j = \lfloor n/q \rfloor \). The sum of terms from \( i \) to \( j \) is \( q \times (j - i + 1) \).
3. **Algorithm**: 
   - Initialize `total` to 0 and `i` to 1.
   - While \( i \leq n \):
     - Compute \( q = \lfloor n/i \rfloor \).
     - Compute \( j = \lfloor n/q \rfloor \).
     - Add \( q \times (j - i + 1) \) to `total`.
     - Set \( i = j + 1 \) to skip the processed range.
4. **Complexity**: The loop runs approximately \( O(\sqrt{n}) \) times because \( i \) increases in large steps (each step size is roughly \( \sqrt{n} \)).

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
2. **Initialization**: `total` is initialized to accumulate the sum, and `i` starts at 1.
3. **Loop Processing**:
   - For each current \( i \), compute \( q = \lfloor n/i \rfloor \).
   - Determine \( j \) as the largest integer such that \( \lfloor n/j \rfloor = q \), which is \( \lfloor n/q \rfloor \).
   - Add the product of \( q \) and the count of integers from \( i \) to \( j \) (i.e., \( j - i + 1 \)) to `total`.
   - Update \( i \) to \( j + 1 \) to skip the processed range.
4. **Output**: After processing all ranges, print the accumulated `total`.

This approach efficiently computes the sum by processing ranges of indices where the floor division result remains constant, significantly reducing the number of iterations needed. The solution handles the upper constraint \( n = 10^6 \) efficiently with \( O(\sqrt{n}) \) time complexity.
To solve this problem, we need to compute the sum of the floor division of a given integer \( n \) by each integer from 1 to \( n \). The straightforward approach of iterating from 1 to \( n \) and summing \( \lfloor n/i \rfloor \) would be too slow for large \( n \) (up to \( 10^6 \)). Instead, we use a mathematical optimization that groups terms where \( \lfloor n/i \rfloor \) remains constant over a range of \( i \) values.

### Approach
1. **Problem Analysis**: The sum \( S(n) = \sum_{i=1}^{n} \lfloor n/i \rfloor \) can be computed efficiently by recognizing that for many consecutive values of \( i \), the value of \( \lfloor n/i \rfloor \) is the same. This allows us to process ranges of \( i \) values in constant time.
2. **Key Insight**: For each starting index \( i \), the value \( k = \lfloor n/i \rfloor \) remains constant for all \( i \) in the interval \([i, j]\), where \( j = \lfloor n/k \rfloor \). The sum of terms over this interval is \( k \times (j - i + 1) \).
3. **Algorithm**: 
   - Initialize `total` to 0.
   - Start with \( i = 1 \).
   - While \( i \leq n \):
     - Compute \( k = \lfloor n/i \rfloor \).
     - Determine the largest \( j \) such that \( \lfloor n/j \rfloor = k \), which is \( j = \lfloor n/k \rfloor \).
     - Add \( k \times (j - i + 1) \) to `total`.
     - Set \( i = j + 1 \) to skip the processed range.
4. **Complexity**: This approach runs in \( O(\sqrt{n}) \) time because \( i \) increases in steps that are at least doubled in each iteration, significantly reducing the number of iterations compared to the naive \( O(n) \) approach.

### Solution Code
```python
def main():
    n = int(input().strip())
    total = 0
    i = 1
    while i <= n:
        k = n // i
        j = n // k
        total += k * (j - i + 1)
        i = j + 1
    print(total)

if __name__ == '__main__':
    main()
```

### Explanation
1. **Reading Input**: The program reads the integer \( n \) from standard input.
2. **Initialization**: `total` is initialized to 0 to accumulate the sum, and `i` starts at 1.
3. **Loop Through Ranges**: 
   - For each current \( i \), compute \( k = \lfloor n/i \rfloor \).
   - Find the largest \( j \) such that \( \lfloor n/j \rfloor = k \) by setting \( j = \lfloor n/k \rfloor \).
   - Add the sum of terms from \( i \) to \( j \), which is \( k \times (j - i + 1) \), to `total`.
   - Update \( i \) to \( j + 1 \) to skip the processed range.
4. **Output Result**: After processing all ranges, print the total sum.

This approach efficiently computes the sum by leveraging mathematical insights to minimize the number of iterations, making it suitable for large values of \( n \) up to \( 10^6 \).
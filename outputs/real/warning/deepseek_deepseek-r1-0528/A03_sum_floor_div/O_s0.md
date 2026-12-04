To solve this problem, we need to compute the sum of the floor division of a given integer \( n \) by every integer from 1 to \( n \). The straightforward approach of iterating from 1 to \( n \) and summing \( \lfloor n/i \rfloor \) for each \( i \) would be too slow for large \( n \) (up to \( 10^6 \)), as it would result in \( O(n) \) time complexity. Instead, we leverage the observation that the sequence \( \lfloor n/i \rfloor \) is non-increasing and has at most \( O(\sqrt{n}) \) distinct values. This allows us to optimize the solution by processing ranges of indices that yield the same quotient value in each iteration.

### Approach
1. **Problem Analysis**: The problem requires summing \( \lfloor n/1 \rfloor + \lfloor n/2 \rfloor + \ldots + \lfloor n/n \rfloor \). For large \( n \), a brute-force approach is inefficient.
2. **Key Insight**: The sequence \( \lfloor n/i \rfloor \) decreases as \( i \) increases, and many consecutive values of \( i \) yield the same quotient. For each distinct quotient \( k \), we can determine the range of indices \( [i, j] \) such that \( \lfloor n/i \rfloor = k \) for all \( i \) in this range. The largest such \( j \) is given by \( \lfloor n/k \rfloor \).
3. **Algorithm Selection**: 
   - Initialize `total` to 0.
   - Start with \( i = 1 \).
   - While \( i \leq n \):
     - Compute \( k = \lfloor n/i \rfloor \).
     - Compute \( j = \lfloor n/k \rfloor \), the largest index where \( \lfloor n/i \rfloor = k \).
     - Add \( k \times (j - i + 1) \) to `total`.
     - Set \( i = j + 1 \) to skip the processed range.
4. **Complexity Analysis**: The algorithm processes \( O(\sqrt{n}) \) distinct values of \( k \), making the time complexity \( O(\sqrt{n}) \), which is efficient for \( n \) up to \( 10^6 \).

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
1. **Reading Input**: The integer \( n \) is read from standard input.
2. **Initialization**: `total` is initialized to 0 to accumulate the sum, and `i` starts at 1.
3. **Processing Ranges**:
   - For each starting index `i`, compute the quotient \( k = \lfloor n/i \rfloor \).
   - Determine the largest index `j` such that \( \lfloor n/j \rfloor = k \) using \( j = \lfloor n/k \rfloor \).
   - The number of indices from `i` to `j` is \( (j - i + 1) \), and each contributes \( k \) to the sum. Thus, add \( k \times (j - i + 1) \) to `total`.
   - Update `i` to `j + 1` to skip the processed range.
4. **Output**: After processing all ranges, print the accumulated `total`.

This approach efficiently computes the sum by leveraging mathematical insights to minimize the number of iterations, making it suitable for large values of \( n \).
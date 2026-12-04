To solve this problem, we need to compute the sum of the floor divisions of a given integer \( n \) by each integer from 1 to \( n \). The challenge lies in efficiently calculating this sum for very large values of \( n \) (up to \( 10^{12} \)) without resorting to a brute-force approach, which would be computationally infeasible.

### Approach
1. **Problem Analysis**: The problem requires summing \( \text{floor}(n/1) + \text{floor}(n/2) + \ldots + \text{floor}(n/n) \). Directly computing each term for \( n \) up to \( 10^{12} \) is impractical due to the high computational complexity (\( O(n) \)).
2. **Key Insight**: The values of \( \text{floor}(n/i) \) remain constant over ranges of \( i \). For each starting index \( i \), we can determine the largest index \( j \) such that \( \text{floor}(n/i) = \text{floor}(n/j) \). This allows us to compute the contribution of all terms in the range \( [i, j] \) in constant time.
3. **Algorithm Selection**: Using the insight above, we iterate through ranges of \( i \) where the quotient \( q = \text{floor}(n/i) \) remains the same. For each such range, we calculate the number of terms \( (j - i + 1) \) and multiply by \( q \), then add this to the total sum. The next range starts at \( j + 1 \).
4. **Complexity Analysis**: The number of distinct values of \( \text{floor}(n/i) \) is approximately \( O(\sqrt{n}) \), making the algorithm efficient even for \( n = 10^{12} \).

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
   - For each current index \( i \), compute the quotient \( q = \text{floor}(n/i) \).
   - Determine the largest index \( j \) such that \( \text{floor}(n/j) = q \) using \( j = \text{floor}(n/q) \).
   - Add the contribution of all terms from \( i \) to \( j \), which is \( q \times (j - i + 1) \), to the total sum.
   - Update \( i \) to \( j + 1 \) to skip the processed range.
4. **Output Result**: After processing all ranges, print the total sum.

This approach efficiently computes the sum by leveraging mathematical insights to minimize the number of operations, making it feasible for very large values of \( n \).
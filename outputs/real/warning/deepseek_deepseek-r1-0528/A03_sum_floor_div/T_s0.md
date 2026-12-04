To solve this problem, we need to compute the sum of the floor divisions of a given integer \( n \) by each integer from 1 to \( n \). The challenge lies in efficiently calculating this sum for very large values of \( n \) (up to \( 10^{12} \)) without resorting to a brute-force approach, which would be computationally infeasible.

### Approach
1. **Problem Analysis**: The problem requires summing \( \text{floor}(n/i) \) for \( i \) from 1 to \( n \). Directly computing each term for large \( n \) (e.g., \( 10^{12} \)) is impractical due to the high time complexity \( O(n) \).

2. **Key Insight**: The values of \( \text{floor}(n/i) \) remain constant over ranges of \( i \). For each quotient \( q = \text{floor}(n/i) \), there exists a range \( [i, j] \) where \( \text{floor}(n/k) = q \) for all \( k \) in \( [i, j] \). The upper bound \( j \) of this range can be derived as \( j = \text{floor}(n/q) \).

3. **Algorithm Selection**: 
   - Iterate \( i \) from 1 to \( n \), but instead of processing each \( i \) individually, compute the range \( [i, j] \) where the quotient \( q \) remains the same.
   - For each \( i \), calculate \( q = \text{floor}(n/i) \).
   - Determine \( j = \text{floor}(n/q) \), the largest integer such that \( \text{floor}(n/k) = q \) for all \( k \) in \( [i, j] \).
   - Add \( q \times (j - i + 1) \) to the total sum.
   - Set \( i = j + 1 \) to skip the processed range, reducing the number of iterations significantly.

4. **Complexity Analysis**: The algorithm processes ranges of \( i \) values in each iteration, reducing the number of iterations to approximately \( O(\sqrt{n}) \). This makes the solution efficient even for \( n = 10^{12} \).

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
2. **Initialization**: The total sum is initialized to 0, and the starting index \( i \) is set to 1.
3. **Loop Through Ranges**:
   - For each current \( i \), compute the quotient \( q = \text{floor}(n/i) \).
   - Determine the largest index \( j \) such that \( \text{floor}(n/k) = q \) for all \( k \) in \( [i, j] \) using \( j = \text{floor}(n/q) \).
   - Add the contribution of the current range to the total sum: \( q \times (j - i + 1) \).
   - Update \( i \) to \( j + 1 \) to skip the processed range.
4. **Output Result**: After processing all ranges, the total sum is printed.

This approach efficiently computes the sum by leveraging mathematical insights to minimize the number of iterations, making it suitable for very large values of \( n \).
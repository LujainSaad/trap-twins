
To solve this problem, we need to compute the sum of the floor division of a given integer \( n \) by each integer from 1 to \( n \). The challenge lies in efficiently calculating this sum for very large values of \( n \) (up to \( 10^{12} \)), where a brute-force approach would be infeasible due to time constraints.

### Approach
1. **Problem Analysis**: The problem requires calculating \( S(n) = \sum_{i=1}^{n} \left\lfloor \frac{n}{i} \right\rfloor \). For large \( n \) (e.g., \( 10^{12} \)), iterating from 1 to \( n \) directly is impractical because it would take \( O(n) \) time, which is too slow.
2. **Key Insight**: The values of \( \left\lfloor \frac{n}{i} \right\rfloor \) remain constant for ranges of \( i \). For each unique quotient \( q = \left\lfloor \frac{n}{i} \right\rfloor \), we can determine the range of \( i \) values that produce this quotient. Specifically, the largest \( j \) such that \( \left\lfloor \frac{n}{j} \right\rfloor = q \) is \( j = \left\lfloor \frac{n}{q} \right\rfloor \).
3. **Algorithm Selection**: Instead of processing each \( i \) individually, we process ranges of \( i \) that yield the same quotient \( q \). For each starting \( i \), we compute \( q = \left\lfloor \frac{n}{i} \right\rfloor \) and \( j = \left\lfloor \frac{n}{q} \right\rfloor \). The number of terms with quotient \( q \) is \( (j - i + 1) \), and their contribution to the sum is \( q \times (j - i + 1) \). We then set \( i = j + 1 \) to skip to the next range.
4. **Complexity Analysis**: This approach reduces the time complexity to \( O(\sqrt{n}) \) because the number of distinct values of \( q \) is approximately \( 2\sqrt{n} \). This is efficient enough for \( n \) up to \( 10^{12} \).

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
2. **Initialization**: It initializes `total` to accumulate the sum and `i` to 1, starting the loop from the first divisor.
3. **Processing Ranges**: For each current \( i \):
   - **Compute Quotient**: \( q \) is calculated as \( \left\lfloor \frac{n}{i} \right\rfloor \).
   - **Determine Range End**: \( j \) is found as the largest integer such that \( \left\lfloor \frac{n}{j} \right\rfloor = q \), which is \( \left\lfloor \frac{n}{q} \right\rfloor \).
   - **Update Sum**: The sum is incremented by \( q \times (j - i + 1) \), accounting for all integers from \( i \) to \( j \) that contribute \( q \) to the sum.
   - **Skip Processed Range**: \( i \) is set to \( j + 1 \) to move to the next range of divisors.
4. **Output Result**: After processing all ranges, the total sum is printed.

This approach efficiently computes the sum by leveraging mathematical insights to minimize the number of iterations, making it suitable for very large values of \( n \).
Yes, this problem matches a well-known problem called the **divisor summatory function**. 

### Well-Known Problem: Divisor Summatory Function
The divisor summatory function is defined as \( D(n) = \sum_{k=1}^{n} d(k) \), where \( d(k) \) is the number of divisors of \( k \). However, there is a well-known identity that states:
\[
D(n) = \sum_{k=1}^{n} d(k) = \sum_{k=1}^{n} \left\lfloor \frac{n}{k} \right\rfloor
\]
This identity shows that the divisor summatory function \( D(n) \) is equivalent to the sum of floor divisions \( \sum_{k=1}^{n} \left\lfloor \frac{n}{k} \right\rfloor \).

### Differences in This Version
The only difference is in the problem statement:
- **Well-known version**: Typically presented as computing the sum of the number of divisors for all integers from 1 to \( n \) (i.e., \( \sum_{k=1}^{n} d(k) \)).
- **This version**: Presented as computing the sum of floor divisions \( \sum_{k=1}^{n} \left\lfloor \frac{n}{k} \right\rfloor \) without mentioning divisors or divisor functions.

Despite the difference in presentation, the mathematical computation and the result are identical. The efficient solution using range-based grouping (as implemented in the provided code) is standard for both interpretations.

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
- **Reading Input**: The integer \( n \) is read from standard input.
- **Initialization**: The total sum is initialized to 0, and the starting index \( i \) is set to 1.
- **Loop Through Ranges**:
  - For each current \( i \), compute \( q = \left\lfloor \frac{n}{i} \right\rfloor \).
  - Determine the largest \( j \) such that \( \left\lfloor \frac{n}{k} \right\rfloor = q \) for all \( k \) in \( [i, j] \). This \( j \) is given by \( \left\lfloor \frac{n}{q} \right\rfloor \).
  - Add \( q \times (j - i + 1) \) to the total sum (accounting for all terms in the range \( [i, j] \)).
  - Update \( i \) to \( j + 1 \) to skip the processed range.
- **Output Result**: After processing all ranges, the total sum is printed.

This approach efficiently computes the sum in \( O(\sqrt{n}) \) time, making it suitable for large \( n \) (up to \( 10^{12} \)).
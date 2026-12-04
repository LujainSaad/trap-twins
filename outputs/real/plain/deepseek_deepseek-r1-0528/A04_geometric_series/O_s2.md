To solve this problem, we need to compute the sum of a geometric series modulo \( m \). The geometric series is given by \( S = a^0 + a^1 + a^2 + \ldots + a^{n-1} \). The challenge is to compute this sum efficiently, especially given the constraints where \( n \) can be as large as \( 10^6 \) and \( a \) and \( m \) can be as large as \( 10^9 \).

### Approach
1. **Special Cases Handling**:
   - **Case \( a = 0 \)**: The sum \( S \) is always 1 (since \( a^0 = 1 \) and all subsequent terms are 0). Thus, the result is \( 1 \mod m \).
   - **Case \( a = 1 \)**: The sum \( S \) is simply \( n \) (each term is 1). Thus, the result is \( n \mod m \).

2. **General Case (\( a \geq 2 \))**:
   - **Geometric Series Formula**: The sum \( S \) can be expressed as \( \frac{a^n - 1}{a - 1} \). However, direct computation using this formula is problematic under modulo arithmetic due to division.
   - **Modulo Handling**: To handle division under modulo, we compute the numerator \( (a^n - 1) \) modulo \( m \times (a - 1) \). This allows us to later divide by \( (a - 1) \) directly in integer arithmetic because \( (a^n - 1) \) is divisible by \( (a - 1) \).
   - **Efficient Exponentiation**: We use Python's built-in `pow` function with three arguments for efficient computation of \( a^n \mod \text{modulus} \), where modulus is \( m \times (a - 1) \). This function uses exponentiation by squaring, which operates in \( O(\log n) \) time.
   - **Result Calculation**: After computing \( t = a^n \mod \text{modulus} \), we compute \( r = (t - 1) \mod \text{modulus} \). The result \( S \) is then \( r \) divided by \( (a - 1) \), which is an integer division. Since \( r \) is less than \( \text{modulus} = m \times (a - 1) \), \( S \) will be less than \( m \), so \( S \mod m \) is simply \( S \).

### Solution Code
```python
def main():
    import sys
    a, n, m = map(int, sys.stdin.readline().split())
    if a == 0:
        print(1 % m)
    elif a == 1:
        print(n % m)
    else:
        d = a - 1
        modulus = m * d
        t = pow(a, n, modulus)
        r = (t - 1) % modulus
        s = r // d
        print(s)

if __name__ == '__main__':
    main()
```

### Explanation
1. **Reading Input**: The program reads three integers \( a \), \( n \), and \( m \) from standard input.
2. **Special Cases**:
   - If \( a = 0 \), the sum is 1, so it prints \( 1 \mod m \).
   - If \( a = 1 \), the sum is \( n \), so it prints \( n \mod m \).
3. **General Case**:
   - **Modulus Calculation**: The modulus is set to \( m \times (a - 1) \).
   - **Exponentiation**: Computes \( t = a^n \mod \text{modulus} \) efficiently using Python's `pow` function.
   - **Numerator Adjustment**: Computes \( r = (t - 1) \mod \text{modulus} \). This adjustment ensures \( r \) is non-negative.
   - **Division**: The result \( S \) is obtained by integer division of \( r \) by \( (a - 1) \). Since \( r \) is divisible by \( (a - 1) \), this division is exact.
4. **Output**: The result \( S \) is printed, which is already within the range \( [0, m-1] \).

This approach efficiently handles large values of \( n \) by leveraging mathematical insights and modular arithmetic, ensuring optimal performance even for the upper constraint limits.
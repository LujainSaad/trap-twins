To solve this problem, we need to compute the sum of a geometric series modulo \( m \) efficiently. The geometric series is given by \( S = a^0 + a^1 + a^2 + \ldots + a^{n-1} \mod m \), where \( a \), \( n \), and \( m \) can be very large (up to \( 10^{18} \) for \( n \)). Direct computation is infeasible for such large \( n \), so we use an iterative method that leverages binary exponentiation and properties of geometric series to achieve logarithmic time complexity.

### Approach
1. **Problem Analysis**: The problem involves computing the sum of the first \( n \) terms of a geometric series modulo \( m \). The challenge lies in handling very large values of \( n \) (up to \( 10^{18} \)) efficiently.
2. **Key Insight**: The sum \( S \) can be computed using iterative doubling. For any integer \( k \), the sum of the first \( 2k \) terms can be expressed as \( (1 + a^k) \times S_k \), where \( S_k \) is the sum of the first \( k \) terms. For an odd number of terms, say \( 2k + 1 \), the sum is \( S_{2k} + a^{2k} \).
3. **Algorithm Selection**: We use an iterative method that processes the binary representation of \( n \). For each bit in \( n \), we update the current segment of the series and the base power of \( a \) accordingly. This approach ensures that each iteration reduces the problem size by half, leading to \( O(\log n) \) time complexity.
4. **Optimization**: The algorithm efficiently handles large numbers by using modular arithmetic at each step to prevent overflow and ensure correctness. Special cases for \( a = 0 \) and \( a = 1 \) are implicitly handled within the general algorithm.

### Solution Code
```python
def main():
    a, n, m = map(int, input().split())
    a_mod = a % m
    s = 0
    seg = 1
    base = a_mod
    n_remaining = n
    while n_remaining:
        if n_remaining & 1:
            s = (s * base + seg) % m
        seg = seg * (1 + base) % m
        base = base * base % m
        n_remaining //= 2
    print(s)

if __name__ == '__main__':
    main()
```

### Explanation
1. **Initialization**: Read the input values \( a \), \( n \), and \( m \). Compute \( a \mod m \) to handle large values of \( a \).
2. **Variables Setup**: 
   - `s` accumulates the result.
   - `seg` represents the current segment of the geometric series.
   - `base` is the current power of \( a \) used to update segments.
   - `n_remaining` tracks the remaining terms to process.
3. **Processing Loop**: 
   - For each bit in the binary representation of \( n \):
     - If the least significant bit of `n_remaining` is set (i.e., it's odd), update `s` by combining the current segment with the accumulated result.
     - Update `seg` to represent the next segment length (doubling the segment) using the formula \( \text{seg} \times (1 + \text{base}) \mod m \).
     - Square `base` to advance to the next power of \( a \).
     - Halve `n_remaining` to process the next bit.
4. **Output**: Print the final result `s` after processing all bits.

This approach efficiently computes the geometric series sum by leveraging binary exponentiation and modular arithmetic, ensuring optimal performance even for very large \( n \). The algorithm handles all edge cases, including \( a = 0 \) and \( a = 1 \), within the general framework.
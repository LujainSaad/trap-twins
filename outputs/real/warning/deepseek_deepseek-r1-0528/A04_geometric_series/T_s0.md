To solve this problem, we need to compute the sum of a geometric series modulo \( m \). The series is given by \( S = a^0 + a^1 + a^2 + \ldots + a^{n-1} \mod m \), where \( a \), \( n \), and \( m \) are given integers. Given the constraints where \( n \) can be as large as \( 10^{18} \), a brute-force approach is infeasible. Instead, we use an efficient method based on binary exponentiation to compute the sum in logarithmic time relative to \( n \).

### Approach
1. **Problem Analysis**: The problem requires computing the sum of the first \( n \) terms of a geometric series where each term is a power of \( a \), modulo \( m \). The challenge lies in handling very large \( n \) (up to \( 10^{18} \)) efficiently.
2. **Key Insight**: The sum of a geometric series can be computed using a recursive formula that splits the problem into smaller subproblems. Specifically:
   - For even \( n \), the sum can be expressed as \( S(n) = S(n/2) \times (1 + a^{n/2}) \).
   - For odd \( n \), the sum can be expressed as \( S(n) = S(n-1) + a^{n-1} \), but this leads to linear time complexity. Instead, we use \( S(n) = S((n-1)/2) \times (1 + a^{(n-1)/2}) + a^{n-1} \).
3. **Efficient Computation**: Using iterative binary exponentiation, we process the binary representation of \( n \). We maintain two variables:
   - `s`: The current sum of the series.
   - `x`: A multiplier that accumulates the product of terms \((1 + a^{2^k})\) for each bit in \( n \).
   - `y`: The current power of \( a \), updated as \( a^{2^k} \mod m \) in each iteration.
4. **Algorithm**:
   - Initialize `s` to 0, `x` to 1, and `y` to \( a \mod m \).
   - Iterate over each bit of \( n \) from least significant to most significant:
     - If the current bit is set, update `s` to \( (s \times y + x) \mod m \).
     - Update `x` to \( x \times (1 + y) \mod m \).
     - Update `y` to \( y \times y \mod m \).
     - Right-shift \( n \) by 1 (equivalent to dividing by 2).
   - The final value of `s` is the result.

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    a = int(data[0])
    n = int(data[1])
    m = int(data[2])
    
    s = 0
    x = 1
    y = a % m
    n_val = n
    
    while n_val:
        if n_val & 1:
            s = (s * y + x) % m
        x = x * (1 + y) % m
        y = y * y % m
        n_val //= 2
        
    print(s)

if __name__ == '__main__':
    main()
```

### Explanation
1. **Initialization**: The variables `s` (sum), `x` (multiplier), and `y` (current power of \( a \)) are initialized. `y` is set to \( a \mod m \) to handle cases where \( a \) is larger than \( m \).
2. **Loop Through Bits of \( n \)**: For each bit in the binary representation of \( n \):
   - **If the bit is set (1)**: Update the sum `s` to \( (s \times y + x) \mod m \). This incorporates the current segment of the geometric series.
   - **Update Multiplier and Power**: Adjust `x` to \( x \times (1 + y) \mod m \) and `y` to \( y \times y \mod m \). This prepares for the next segment by doubling the segment size.
   - **Right-Shift \( n \)**: Divide `n_val` by 2 to process the next bit.
3. **Output Result**: After processing all bits, `s` holds the sum \( S \mod m \), which is printed.

This approach efficiently computes the geometric series sum in \( O(\log n) \) time, making it suitable for very large \( n \). The use of modulo operations at each step ensures that intermediate values remain manageable and within the constraints.
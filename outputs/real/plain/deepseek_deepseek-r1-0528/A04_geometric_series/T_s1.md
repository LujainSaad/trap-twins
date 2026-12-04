
To solve this problem, we need to compute the sum of a geometric series modulo \( m \). The series is given by \( S = a^0 + a^1 + a^2 + \ldots + a^{n-1} \mod m \). Given the constraints where \( n \) can be as large as \( 10^{18} \), a brute-force approach is infeasible. Instead, we use an efficient logarithmic-time approach based on exponentiation by squaring and properties of geometric series.

### Approach
1. **Special Cases Handling**:
   - **Case \( a = 0 \)**: The sum \( S \) is \( 1 \mod m \) because \( a^0 = 1 \) and all subsequent terms are zero.
   - **Case \( a = 1 \)**: The sum \( S \) is \( n \mod m \) because each term in the series is 1, and there are \( n \) terms.

2. **General Case (using Exponentiation by Squaring)**:
   - **State Representation**: We maintain two state variables during the computation:
     - `x`: Represents \( a^k \mod m \) for the current segment of terms.
     - `s`: Represents the sum \( a^0 + a^1 + \ldots + a^{k-1} \mod m \) for the current segment.
   - **Base State**: Initialize `base_x` to \( a \mod m \) and `base_s` to \( 1 \mod m \), representing the first term \( a^0 = 1 \).
   - **Iterative Process**:
     - For each bit in the binary representation of \( n \):
       - If the current bit is set, update the result state `(x, s)` by combining it with the base state `(base_x, base_s)`.
       - Double the base state to handle the next segment of terms efficiently.
     - The combination and doubling operations leverage the properties of geometric series to maintain correctness and efficiency.

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    a = int(data[0])
    n = int(data[1])
    m = int(data[2])
    
    x = 1 % m
    s = 0
    base_x = a % m
    base_s = 1 % m
    
    while n:
        if n & 1:
            s = (s + x * base_s) % m
            x = (x * base_x) % m
        base_s = (base_s * (1 + base_x)) % m
        base_x = (base_x * base_x) % m
        n //= 2
    
    print(s)

if __name__ == '__main__':
    main()
```

### Explanation
1. **Initialization**: The variables `x` and `s` are initialized to represent the initial state of zero terms. `base_x` is set to \( a \mod m \) and `base_s` to \( 1 \mod m \), representing the first term of the series.
2. **Loop Through Bits of \( n \)**:
   - **Combining States**: For each set bit in \( n \), the current result state `(x, s)` is updated by adding the contribution of the base state `(base_x, base_s)`. Specifically:
     - `s` is updated to \( (s + x \times base_s) \mod m \).
     - `x` is updated to \( (x \times base_x) \mod m \).
   - **Doubling the Base State**: The base state is doubled to handle the next segment of terms:
     - `base_s` becomes \( (base_s \times (1 + base_x)) \mod m \).
     - `base_x` becomes \( (base_x \times base_x) \mod m \).
3. **Output**: After processing all bits of \( n \), the variable `s` holds the desired sum \( S \mod m \).

This approach efficiently computes the sum in \( O(\log n) \) time, making it suitable for very large values of \( n \). The use of modulo operations at each step ensures that intermediate results remain within manageable bounds.
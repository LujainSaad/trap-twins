To solve this problem, we need to compute the sum of a geometric series modulo \( m \) efficiently. The geometric series is given by \( S = a^0 + a^1 + a^2 + \ldots + a^{n-1} \mod m \). Given the constraints where \( n \) can be as large as \( 10^{18} \), a brute-force approach is infeasible. Instead, we use a logarithmic time approach inspired by exponentiation by squaring.

### Approach
1. **Problem Analysis**: The problem involves computing the sum of the first \( n \) terms of a geometric series modulo \( m \). The challenge lies in handling very large \( n \) (up to \( 10^{18} \)) efficiently.
2. **Key Insight**: The sum \( S(n) \) can be broken down using a recursive approach similar to exponentiation by squaring. For instance:
   - If \( n \) is even, \( S(n) = S(n/2) \times (1 + a^{n/2}) \).
   - If \( n \) is odd, \( S(n) = 1 + a \times S(n-1) \), which can be further optimized using the even case.
3. **Algorithm Selection**: We use an iterative method to compute the sum by representing the problem in terms of two state variables:
   - `base_x`: Represents \( a^k \mod m \) for a segment of length \( k \).
   - `base_s`: Represents the sum \( S(k) \mod m \) for the same segment.
   These states are updated in each iteration by doubling the segment length (squaring `base_x` and updating `base_s` accordingly). For each set bit in \( n \), we combine the current result with the base state.
4. **Complexity Analysis**: The algorithm processes each bit of \( n \) exactly once, leading to \( O(\log n) \) time complexity, which is efficient for \( n \) up to \( 10^{18} \).

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    a = int(data[0])
    n = int(data[1])
    m = int(data[2])
    
    a_mod = a % m
    res_x = 1
    res_s = 0
    base_x = a_mod
    base_s = 1
    
    while n:
        if n & 1:
            res_s = (res_s + res_x * base_s) % m
            res_x = (res_x * base_x) % m
        base_s = (base_s + base_x * base_s) % m
        base_x = (base_x * base_x) % m
        n >>= 1
    
    print(res_s)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input consists of three integers \( a \), \( n \), and \( m \).
2. **Initialization**: 
   - `a_mod` is \( a \mod m \) to handle large values of \( a \).
   - `res_x` and `res_s` initialize the result state (identity for zero terms).
   - `base_x` and `base_s` initialize the base state for one term (\( a^0 = 1 \)).
3. **Processing Bits of \( n \)**:
   - For each set bit in \( n \), the current result state is combined with the base state using geometric series properties.
   - The base state is updated to represent the next segment length (doubling) by squaring `base_x` and updating `base_s` accordingly.
4. **Output**: After processing all bits, `res_s` holds the sum \( S(n) \mod m \), which is printed.

This approach efficiently computes the geometric series sum in logarithmic time by leveraging bit manipulation and modular arithmetic, making it suitable for very large \( n \).
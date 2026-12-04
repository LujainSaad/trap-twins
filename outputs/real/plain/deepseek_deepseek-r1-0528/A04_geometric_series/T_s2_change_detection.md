To solve this problem, we need to compute the sum of a geometric series modulo \( m \) efficiently. The geometric series is given by \( S = a^0 + a^1 + a^2 + \ldots + a^{n-1} \mod m \). Given the constraints where \( n \) can be as large as \( 10^{18} \), a brute-force approach is infeasible. Instead, we use an iterative method inspired by exponentiation by squaring to compute the sum in logarithmic time relative to \( n \).

### Approach
1. **Problem Analysis**: The problem involves computing the sum of the first \( n \) terms of a geometric series modulo \( m \). The challenge lies in handling very large \( n \) efficiently.
2. **Key Insight**: The sum can be computed using a divide-and-conquer strategy. For any \( k \), the sum \( S(k) = 1 + a + a^2 + \ldots + a^{k-1} \) can be expressed recursively:
   - If \( k \) is even, \( S(k) = S(k/2) \times (1 + a^{k/2}) \).
   - If \( k \) is odd, \( S(k) = S((k-1)/2) \times (1 + a^{(k-1)/2}) + a^{k-1} \).
3. **Iterative Method**: We use an iterative approach to avoid recursion depth issues. We maintain:
   - `s`: The accumulated sum so far.
   - `t`: The current segment sum (initially 1 for the first term).
   - `r`: The current power of \( a \) (initially \( a \mod m \)).
4. **Binary Traversal**: We process each bit of \( n \) from least significant bit (LSB) to most significant bit (MSB). For each set bit, we update `s` by combining the current segment. We then double the segment length for the next bit by updating `t` and `r`.

### Solution Code
```python
def main():
    a, n, m = map(int, input().split())
    s = 0
    t = 1
    r = a % m
    while n:
        if n & 1:
            s = (s * r + t) % m
        t = t * (1 + r) % m
        r = r * r % m
        n //= 2
    print(s)

if __name__ == '__main__':
    main()
```

### Explanation
1. **Initialization**: We start by reading the input values \( a \), \( n \), and \( m \). We initialize `s` (accumulated sum) to 0, `t` (current segment sum) to 1, and `r` (current power of \( a \)) to \( a \mod m \).
2. **Bit Processing**: We process each bit of \( n \) from LSB to MSB:
   - **If the current bit is set (i.e., \( n \& 1 \) is true)**: Update `s` to \( (s \times r + t) \mod m \). This combines the accumulated sum with the current segment sum.
   - **Update Segment**: Double the segment length by updating `t` to \( t \times (1 + r) \mod m \) and `r` to \( r \times r \mod m \).
   - **Shift Bits**: Right-shift \( n \) by 1 bit (equivalent to \( n //= 2 \)).
3. **Output Result**: After processing all bits, print the accumulated sum `s`.

This approach efficiently computes the geometric series sum by leveraging binary exponentiation principles, reducing the time complexity from \( O(n) \) to \( O(\log n) \), which is crucial for handling very large \( n \) (up to \( 10^{18} \)). The modulo operations ensure intermediate values remain manageable, preventing overflow and adhering to the problem constraints.
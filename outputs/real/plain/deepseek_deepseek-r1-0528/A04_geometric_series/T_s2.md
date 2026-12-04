To solve this problem, we need to compute the sum of a geometric series modulo \( m \) efficiently. The geometric series is given by \( S = a^0 + a^1 + a^2 + \ldots + a^{n-1} \mod m \). Given the constraints where \( n \) can be as large as \( 10^{18} \), a brute-force approach is infeasible. Instead, we use an iterative method inspired by exponentiation by squaring to compute the sum in logarithmic time relative to \( n \).

### Approach
1. **Problem Analysis**: The problem involves computing the sum of the first \( n \) terms of a geometric series modulo \( m \). The challenge lies in handling very large \( n \) efficiently.
2. **Key Insight**: The sum can be computed using a divide-and-conquer strategy. For any \( k \), the sum \( S(k) = 1 + a + a^2 + \ldots + a^{k-1} \) can be expressed recursively:
   - If \( k \) is even, \( S(k) = S(k/2) \times (1 + a^{k/2}) \).
   - If \( k \) is odd, \( S(k) = S((k-1)/2) \times (1 + a^{(k-1)/2}) + a^{k-1} \).
3. **Iterative Method**: We use an iterative approach to avoid recursion depth issues. We maintain:
   - `s_total`: The accumulated sum so far.
   - `s_seg`: The sum of the current segment (initially 1 for the first term).
   - `t_seg`: The current power of \( a \) (initially \( a \mod m \)).
4. **Binary Traversal**: We process each bit of \( n \) from least significant bit (LSB) to most significant bit (MSB). For each set bit, we update `s_total` by combining the current segment. We then double the segment length for the next bit by updating `s_seg` and `t_seg`.

### Solution
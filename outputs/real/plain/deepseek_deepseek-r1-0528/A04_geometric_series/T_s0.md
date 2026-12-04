To solve this problem, we need to compute the sum of a geometric series modulo \( m \) efficiently. The geometric series is given by \( S = a^0 + a^1 + a^2 + \ldots + a^{n-1} \). Given the constraints where \( n \) can be as large as \( 10^{18} \), a brute-force approach is infeasible. Instead, we use an efficient method inspired by exponentiation by squaring to compute the sum in logarithmic time relative to \( n \).

### Approach
1. **Problem Analysis**: The sum \( S \) of the geometric series can be expressed as \( S = \sum_{i=0}^{n-1} a^i \). Direct computation for large \( n \) is impractical, so we leverage mathematical insights to break the problem into manageable parts.
2. **Key Insight**: The sum can be computed using a recursive approach similar to exponentiation by squaring. For any positive integer \( k \), the sum of the first \( k \) terms can be combined from sums of smaller segments. Specifically:
   - For a segment of length \( k \), the sum \( S_k \) and the next term multiplier \( T_k = a^k \) can be used to build larger segments.
   - Combining two segments of lengths \( k \) and \( l \) gives:
     - Combined sum: \( S_{k+l} = S_k + T_k \cdot S_l \)
     - Next term multiplier: \( T_{k+l} = T_k \cdot T_l \)
3. **Algorithm Selection**: We use an iterative method where we process the binary representation of \( n \). For each bit set in \( n \), we incorporate the corresponding segment into our result. The segments are doubled in each iteration to cover larger portions of the series efficiently.
4. **Complexity Analysis**: The algorithm processes each bit of \( n \) once, leading to \( O(\log n) \) iterations. Each iteration involves a constant number of arithmetic operations, making the overall complexity \( O(\log n) \), which is optimal for the given constraints.

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    a = int(data[0])
    n = int(data[1])
    m = int(data[2])
    
    res_s = 0
    res_t = 1
    base_s = 1
    base_t = a % m
    
    while n:
        if n & 1:
            res_s = (res_s + res_t * base_s) % m
            res_t = (res_t * base_t) % m
        base_s = (base_s + base_t * base_s) % m
        base_t = (base_t * base_t) % m
        n //= 2
        
    print(res_s)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Initialization**: We start with `res_s = 0` (sum for zero terms) and `res_t = 1` (multiplier for the next term, initialized to \( a^0 = 1 \)). The base segment is initialized to `base_s = 1` (sum of the first term) and `base_t = a % m` (the next term multiplier for the base segment).
2. **Processing Bits of \( n \)**:
   - For each set bit in \( n \), we update the result by combining the current result segment with the base segment. The sum becomes `res_s + res_t * base_s`, and the next term multiplier becomes `res_t * base_t`, both taken modulo \( m \).
   - The base segment is then doubled in length by updating `base_s` to `base_s + base_t * base_s` (sum of the doubled segment) and `base_t` to `base_t * base_t` (next term multiplier for the doubled segment), again modulo \( m \).
3. **Loop Until \( n \) is Zero**: The loop continues processing each bit of \( n \) by right-shifting \( n \) (equivalent to integer division by 2) until \( n \) becomes zero.
4. **Output Result**: After processing all bits, `res_s` holds the sum \( S \mod m \), which is printed as the result.

This approach efficiently computes the geometric series sum by leveraging segment doubling and bit manipulation, ensuring optimal performance even for very large \( n \).
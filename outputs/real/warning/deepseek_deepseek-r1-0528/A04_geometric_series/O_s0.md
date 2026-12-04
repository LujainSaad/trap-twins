To solve this problem, we need to compute the sum of a geometric series modulo \( m \). The geometric series is given by \( S = a^0 + a^1 + a^2 + \ldots + a^{n-1} \). The challenge is to compute this sum efficiently, especially given the constraints where \( n \) can be as large as \( 10^6 \).

### Approach
1. **Problem Analysis**: The problem involves calculating the sum of the first \( n \) terms of a geometric series where each term is a power of \( a \). The result needs to be computed modulo \( m \). Direct computation of each term individually would be too slow for large \( n \) (up to \( 10^6 \)), so we need a more efficient method.
2. **Key Insight**: The sum of a geometric series can be computed using a recursive doubling approach (exponentiation by squaring). This method allows us to compute the sum in \( O(\log n) \) time by breaking down the problem into smaller subproblems and combining their results.
3. **Algorithm Selection**: We use an iterative method that processes the binary representation of \( n \). For each bit in \( n \), we update our result by combining the current base block (a segment of the series) if the bit is set. The base block is then doubled in size for the next iteration.
4. **Complexity Analysis**: The algorithm runs in \( O(\log n) \) time because each iteration processes one bit of \( n \). This is efficient even for the upper constraint \( n = 10^6 \), which requires only about 20 iterations.

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    a = int(data[0])
    n = int(data[1])
    m = int(data[2])
    
    res_a = 1
    res_f = 0
    base_a = a % m
    base_f = 1
    
    k = n
    while k:
        if k & 1:
            res_f = (res_f + res_a * base_f) % m
            res_a = (res_a * base_a) % m
        base_f = (base_f * (1 + base_a)) % m
        base_a = (base_a * base_a) % m
        k //= 2
    
    print(res_f)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Initialization**: We start with `res_a` (the current term multiplier) set to 1 (representing \( a^0 \)) and `res_f` (the current sum) set to 0. The base values `base_a` (the current base term) and `base_f` (the sum of the current base block) are initialized to \( a \mod m \) and 1, respectively.
2. **Processing Bits**: For each bit in the binary representation of \( n \):
   - **If the bit is set (1)**: Update the result sum `res_f` by adding the product of the current result multiplier `res_a` and the base sum `base_f`. Then update the result multiplier `res_a` by multiplying it with the base term `base_a`.
   - **Update Base Block**: Double the size of the base block by updating `base_f` to \( \text{base\_f} \times (1 + \text{base\_a}) \mod m \) and `base_a` to \( \text{base\_a}^2 \mod m \).
3. **Output**: After processing all bits, the result sum `res_f` is printed, which is the sum \( S \mod m \).

This approach efficiently computes the geometric series sum by leveraging binary exponentiation principles, ensuring optimal performance even for large values of \( n \).
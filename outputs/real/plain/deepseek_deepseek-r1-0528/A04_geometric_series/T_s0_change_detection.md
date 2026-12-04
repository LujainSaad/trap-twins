This problem is a classic example of computing the sum of a geometric series modulo \( m \), which is a well-known problem in mathematics and programming competitions. Specifically, it involves calculating \( S = \sum_{k=0}^{n-1} a^k \mod m \) efficiently for very large \( n \) (up to \( 10^{18} \)).

### Key Differences from the Standard Problem
1. **Constraints Handling**:
   - **Standard Problem**: Often assumes \( a \) and \( n \) are small enough for direct computation.
   - **This Version**: Requires handling \( a \) up to \( 10^9 \), \( n \) up to \( 10^{18} \), and \( m \) up to \( 10^9 \), necessitating an \( O(\log n) \) algorithm.

2. **Modulo Arithmetic**:
   - **Standard Problem**: Frequently uses the closed-form formula \( S = \frac{a^n - 1}{a - 1} \mod m \), which requires modular inverses.
   - **This Version**: Must avoid division due to potential non-invertibility of \( (a - 1) \) modulo \( m \) (when \( \gcd(a-1, m) \neq 1 \)). Instead, it uses an iterative doubling approach that works for any modulus.

3. **Edge Cases**:
   - **Special Values of \( a \)**:
     - \( a = 0 \): Sum is always \( 1 \) (since \( a^0 = 1 \) and subsequent terms are \( 0 \)).
     - \( a = 1 \): Sum simplifies to \( n \mod m \).
   - **Standard Problem**: Might not explicitly handle these cases.
   - **This Version**: The provided solution inherently handles \( a = 0 \) and \( a = 1 \) without special branching.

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
1. **Initialization**:
   - `res_s` tracks the accumulated sum (initialized to \( 0 \), representing \( 0 \) terms).
   - `res_t` tracks the multiplier for the next segment (initialized to \( 1 \), equivalent to \( a^0 \)).
   - `base_s` holds the sum of the current base segment (initialized to \( 1 \), the first term).
   - `base_t` holds the multiplier for doubling the segment (initialized to \( a \mod m \)).

2. **Binary Processing of \( n \)**:
   - For each bit in \( n \) (from least significant to most):
     - **If bit is set**: Update the result to include the current base segment:
       - `res_s = res_s + res_t * base_s` (add segment scaled by current multiplier).
       - `res_t = res_t * base_t` (update multiplier for next terms).
     - **Double the base segment**:
       - `base_s = base_s + base_t * base_s` (sum of two consecutive segments).
       - `base_t = base_t * base_t` (multiplier for the doubled segment).
   - Right-shift \( n \) to process the next bit.

3. **Output**:
   - After processing all bits, `res_s` holds \( S \mod m \), printed as the result.

This approach efficiently computes the sum in \( O(\log n) \) time by leveraging segment doubling and bit manipulation, handling all edge cases and large constraints effectively.
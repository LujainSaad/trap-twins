
To solve this problem, we need to compute the sum of a geometric series \(a^0 + a^1 + a^2 + \ldots + a^{n-1}\) modulo \(m\) efficiently, especially given the constraints where \(a\) can be as large as \(10^9\), \(n\) up to \(10^6\), and \(m\) up to \(10^9\). The challenge lies in handling these large values efficiently without resorting to a brute-force approach, which would be computationally infeasible.

### Approach
1. **Problem Analysis**: The problem requires computing the sum of the first \(n\) terms of a geometric series where each term is \(a^i\) for \(i\) from 0 to \(n-1\), and then taking the result modulo \(m\). The constraints necessitate an efficient algorithm to avoid the \(O(n)\) time complexity of a straightforward loop.

2. **Key Insight**: The sum of a geometric series can be computed using a recursive doubling approach. This method leverages the properties:
   - For even \(n\): \(S(n) = S(n/2) \times (1 + a^{n/2})\).
   - For odd \(n\): \(S(n) = S(n-1) + a^{n-1}\), which can be transformed into \(S(n) = 1 + a \times S(n-1)\).
   
3. **Algorithm Selection**: We use an iterative method inspired by exponentiation by squaring. This involves maintaining two variables:
   - `res_s`: The accumulated sum of terms processed so far.
   - `res_t`: The multiplier representing \(a^{\text{number of terms processed}}\).
   Additionally, we maintain:
   - `base_s`: The sum of the geometric series for the current segment length.
   - `base_t`: The term \(a^{\text{current segment length}}\).

4. **Efficiency**: The algorithm processes each bit of \(n\) in a loop, effectively reducing \(n\) by half in each iteration. This results in an \(O(\log n)\) time complexity, which is efficient for \(n\) up to \(10^6\).

### Solution Code
```python
data = input().split()
a = int(data[0])
n = int(data[1])
m = int(data[2])

res_s = 0
res_t = 1 % m
base_s = 1 % m
base_t = a % m
k = n
while k:
    if k & 1:
        res_s = (res_s + res_t * base_s) % m
        res_t = (res_t * base_t) % m
    base_s = (base_s * (1 + base_t)) % m
    base_t = (base_t * base_t) % m
    k //= 2

print(res_s)
```

### Explanation
1. **Initialization**: 
   - `res_s` starts at 0, representing the initial sum (no terms processed).
   - `res_t` is initialized to \(1 \mod m\) (the first term \(a^0\)).
   - `base_s` is \(1 \mod m\) (sum of the first segment, which is the first term).
   - `base_t` is \(a \mod m\) (the next term after the first segment).

2. **Loop Through Bits of \(n\)**:
   - For each set bit in \(k\) (initially \(n\)), update the result sum `res_s` by adding the product of the current multiplier `res_t` and the base sum `base_s`. Then update the multiplier `res_t` by multiplying it with `base_t`.
   - Regardless of the bit, update `base_s` to the sum of the geometric series for the next segment length (doubling the current segment) using the formula \(base_s \times (1 + base_t)\). Update `base_t` to \(base_t^2\).
   - Divide \(k\) by 2 (using integer division) to process the next bit.

3. **Output**: After processing all bits, `res_s` holds the desired sum modulo \(m\).

This approach efficiently computes the geometric series sum in logarithmic time relative to \(n\), making it suitable for large values of \(n\), \(a\), and \(m\).
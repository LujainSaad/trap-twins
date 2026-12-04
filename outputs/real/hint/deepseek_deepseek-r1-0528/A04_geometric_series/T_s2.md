To solve this problem, we need to compute the sum of a geometric series \(a^0 + a^1 + a^2 + \ldots + a^{n-1}\) modulo \(m\) efficiently, especially given the constraints where \(n\) can be as large as \(10^{18}\). The straightforward approach of iterating from \(0\) to \(n-1\) and summing the terms is infeasible for such large \(n\). Instead, we use a method based on exponentiation by squaring to compute the sum in logarithmic time relative to \(n\).

### Approach
1. **Problem Analysis**: The problem requires computing the sum of the first \(n\) terms of a geometric series modulo \(m\). The constraints \(0 \leq a \leq 10^9\), \(1 \leq n \leq 10^{18}\), and \(1 \leq m \leq 10^9\) necessitate an efficient algorithm.
2. **Key Insight**: The sum \(S = a^0 + a^1 + \ldots + a^{n-1}\) can be expressed using the formula for geometric series. However, direct computation is impractical for large \(n\). Instead, we use a recursive doubling approach:
   - For even \(n\), split the series into two halves: \(S(n) = S(n/2) \times (1 + a^{n/2})\).
   - For odd \(n\), express it as \(S(n) = 1 + a \times S(n-1)\), where \(n-1\) is even.
3. **Efficient Computation**: Using binary exponentiation, we compute the necessary powers of \(a\) modulo \(m\) efficiently. The algorithm processes the binary representation of \(n-1\) from the most significant bit to the least, doubling the segment size and adjusting for set bits to build the sum incrementally.

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    a = int(data[0])
    n = int(data[1])
    m = int(data[2])
    
    k = n - 1
    if k < 0:
        print(0)
        return
        
    bits = k.bit_length()
    s = 0
    t = 1
    for i in range(bits - 1, -1, -1):
        s = (s * (1 + t)) % m
        t = (t * t) % m
        if (k >> i) & 1:
            t = (t * a) % m
            s = (s + t) % m
            
    result = (1 + s) % m
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input consists of three integers \(a\), \(n\), and \(m\).
2. **Handling Base Case**: If \(n = 1\), the sum is simply \(1 \mod m\).
3. **Binary Processing**:
   - **Initialization**: `s` (sum accumulator) starts at 0, and `t` (current power of \(a\)) starts at 1.
   - **Loop Through Bits**: For each bit in the binary representation of \(k = n-1\) (from the most significant to the least significant):
     - **Doubling Step**: Update `s` to \(s \times (1 + t) \mod m\) and square `t` modulo \(m\).
     - **Bit Check**: If the current bit is set, adjust `t` by multiplying by \(a \mod m\) and add this new `t` to `s` modulo \(m\).
4. **Result Calculation**: The final result is \(1 + s \mod m\), accounting for the \(a^0\) term.

This approach efficiently computes the geometric series sum by leveraging binary exponentiation and bit manipulation, reducing the time complexity from \(O(n)\) to \(O(\log n)\), which is feasible for very large \(n\).
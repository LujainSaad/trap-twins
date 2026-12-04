To solve this problem, we need to compute the sum of a geometric series \(a^0 + a^1 + a^2 + \ldots + a^{n-1}\) modulo \(m\) efficiently. Given the constraints where \(n\) can be as large as \(10^6\), a brute-force approach would be too slow. Instead, we use an optimized logarithmic approach inspired by exponentiation by squaring.

### Approach
1. **Problem Analysis**: The problem involves calculating the sum of the first \(n\) terms of a geometric series modulo \(m\). The geometric series is \(1 + a + a^2 + \ldots + a^{n-1}\). Direct computation for large \(n\) (up to \(10^6\)) is feasible but may not be efficient for very large \(a\) and \(m\). Instead, we use a method that processes the binary representation of \(n\) to compute the sum in \(O(\log n)\) time.

2. **Key Insight**: The sum can be computed using a method similar to exponentiation by squaring. We maintain three variables during the computation:
   - `s`: Accumulates the sum.
   - `t`: Represents the current segment of the geometric series.
   - `base`: Represents \(a^{2^k}\) modulo \(m\) for the current step \(k\).

3. **Algorithm**:
   - Initialize `s` to 0, `t` to 1, and `base` to \(a \mod m\).
   - Iterate over each bit of \(n\) (from least significant to most significant):
     - If the current bit is set (i.e., \(n\) is odd), update `s` to \(s \times base + t \mod m\).
     - Update `t` to \(t \times (base + 1) \mod m\).
     - Update `base` to \(base^2 \mod m\).
     - Right-shift \(n\) by 1 (equivalent to integer division by 2).
   - After processing all bits, `s` holds the desired sum modulo \(m\).

4. **Complexity Analysis**: The algorithm processes each bit of \(n\) exactly once. Since \(n\) can be up to \(10^6\), the number of iterations is \(\log_2(10^6) \approx 20\), making the time complexity \(O(\log n)\). Each iteration involves a constant number of arithmetic operations, which are efficient even for large numbers due to modulo operations.

### Solution Code
```python
import sys

def main():
    data = sys.stdin.readline().split()
    a = int(data[0])
    n = int(data[1])
    m = int(data[2])
    s = 0
    t = 1
    base = a % m
    n0 = n
    while n0:
        if n0 & 1:
            s = (s * base + t) % m
        t = t * (base + 1) % m
        base = (base * base) % m
        n0 //= 2
    print(s)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input consists of three integers \(a\), \(n\), and \(m\).
2. **Initialization**: Initialize `s` (sum accumulator) to 0, `t` (current segment) to 1, and `base` to \(a \mod m\).
3. **Processing Bits**: For each bit in \(n\) (from LSB to MSB):
   - **If the bit is set**: Update `s` to \((s \times base + t) \mod m\). This incorporates the current segment into the sum.
   - **Update Segment**: Multiply `t` by \((base + 1) \mod m\) to prepare the next segment.
   - **Square Base**: Update `base` to \(base^2 \mod m\) to advance the exponent.
   - **Shift \(n\)**: Right-shift \(n\) by 1 to process the next bit.
4. **Output Result**: After processing all bits, print `s`, which holds the sum \(1 + a + a^2 + \ldots + a^{n-1} \mod m\).

This approach efficiently computes the geometric series sum by leveraging binary exponentiation principles, ensuring optimal performance even for large values of \(n\).
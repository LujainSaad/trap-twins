To solve this problem, we need to determine the last person standing in a circle of `n` people where every second person is eliminated in a clockwise manner, starting from person 1. The challenge is to efficiently compute the result for very large values of `n` (up to \(10^{18}\)).

### Approach
1. **Problem Analysis**: The problem is a variation of the Josephus problem with a step size of 2. The key observation here is that the solution can be derived using a mathematical formula rather than simulating the elimination process, which would be computationally infeasible for large `n`.
2. **Insight**: The solution involves expressing `n` as \(2^m + l\), where \(2^m\) is the largest power of two less than or equal to `n`, and \(l\) is the remainder. The last person standing is then given by \(2l + 1\).
3. **Algorithm Selection**: 
   - Compute the largest power of two less than or equal to `n` using bit manipulation. Specifically, the number of bits required to represent `n` gives \(m\) such that \(2^m\) is the largest power of two \(\leq n\).
   - Calculate the remainder \(l = n - 2^m\).
   - The result is \(2l + 1\).
4. **Complexity Analysis**: The operations involved (bit-length calculation, bit shifting, arithmetic operations) are all constant time relative to the number of bits in `n`. For \(n \leq 10^{18}\), the bit-length is at most 60, making the solution efficient with \(O(1)\) time complexity.

### Solution Code
```python
n = int(input().strip())
bits = n.bit_length()
power = 1 << (bits - 1)
remainder = n - power
print(2 * remainder + 1)
```

### Explanation
1. **Reading Input**: The input consists of a single integer `n`, representing the number of people in the circle.
2. **Bit-Length Calculation**: The `bit_length()` method determines the number of bits required to represent `n` in binary. This helps in identifying the largest power of two (\(2^m\)) that is less than or equal to `n`.
3. **Power Calculation**: Using bit shifting, we compute \(2^m\) as `1 << (bits - 1)`.
4. **Remainder Calculation**: The remainder \(l\) is found by subtracting \(2^m\) from `n`.
5. **Result Calculation**: The last person standing is computed as \(2l + 1\) and printed.

This approach efficiently leverages mathematical insights and bit manipulation to solve the problem without simulation, making it suitable for very large values of `n`.
To solve this problem, we need to determine the last person remaining in a circle of `n` people where every second person is eliminated until only one remains. This is a classic Josephus problem with a specific elimination pattern (every second person). The solution leverages a well-known mathematical formula derived from the properties of the Josephus problem for the case where every second person is eliminated.

### Approach
1. **Problem Analysis**: The problem involves simulating the elimination process in a circle of `n` people. However, directly simulating the process for very large `n` (up to \(10^{18}\)) is infeasible due to time and space constraints. Instead, we use a mathematical approach based on the properties of binary representations.
2. **Key Insight**: For the Josephus problem where every second person is eliminated, the position of the last remaining person can be derived using the formula \(2l + 1\), where \(l = n - 2^m\). Here, \(2^m\) is the largest power of two less than or equal to `n`.
3. **Algorithm Selection**: 
   - Compute the largest power of two less than or equal to `n` by determining the bit length of `n` and calculating \(2^{\text{bit\_length} - 1}\).
   - Subtract this power of two from `n` to get the remainder \(l\).
   - Apply the formula \(2l + 1\) to find the last remaining person.
4. **Complexity Analysis**: The operations involve bit manipulation and arithmetic operations, which run in constant time \(O(1)\) for very large numbers (up to \(10^{18}\)), making the solution efficient.

### Solution Code
```python
def main():
    n = int(input().strip())
    m = n.bit_length() - 1
    remainder = n - (1 << m)
    result = 2 * remainder + 1
    print(result)

if __name__ == '__main__':
    main()
```

### Explanation
1. **Reading Input**: The input consists of a single integer `n` representing the number of people in the circle.
2. **Finding Largest Power of Two**: The largest power of two less than or equal to `n` is found using bit manipulation. Specifically, `n.bit_length()` gives the number of bits required to represent `n` in binary. Subtracting 1 from this length gives the exponent \(m\) such that \(2^m\) is the largest power of two not exceeding `n`.
3. **Calculating Remainder**: The remainder \(l\) is computed as \(n - 2^m\).
4. **Computing Result**: The result is derived using the formula \(2l + 1\), which directly gives the position of the last remaining person in the circle.
5. **Output**: The result is printed, which is the solution to the problem.

This approach efficiently computes the solution without simulation, leveraging mathematical insights to handle very large values of `n` optimally.
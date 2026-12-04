To solve this problem, we need to determine the last person remaining in a circle of `n` people where every second person is eliminated in a clockwise manner, starting from person 1. This is a classic Josephus problem with a specific elimination pattern (every second person). The solution leverages a mathematical insight derived from the properties of binary representations and powers of two.

### Approach
1. **Problem Analysis**: The problem involves simulating the elimination process in a circle where every second person is removed until only one remains. The challenge is to find an efficient solution, especially since `n` can be as large as \(10^6\), making a simulation-based approach infeasible.
2. **Key Insight**: The solution can be derived using a known mathematical formula for the Josephus problem when every second person is eliminated. The formula states that the last remaining person's position is given by \(2l + 1\), where \(l = n - 2^m\) and \(2^m\) is the largest power of two less than or equal to `n`.
3. **Algorithm Selection**: 
   - Compute the largest power of two less than or equal to `n` using bit manipulation. Specifically, the highest power of two is found by \(1 << (\text{bit_length of } n - 1)\).
   - Calculate \(l = n - \text{highest power of two}\).
   - The result is then \(2l + 1\).

### Solution Code
```python
n = int(input().strip())
bits = n.bit_length()
highest = 1 << (bits - 1)
result = 2 * (n - highest) + 1
print(result)
```

### Explanation
1. **Reading Input**: The input consists of a single integer `n`, representing the number of people in the circle.
2. **Finding Highest Power of Two**: The number of bits required to represent `n` in binary is determined using `n.bit_length()`. The highest power of two not exceeding `n` is then calculated as \(1 << (\text{bits} - 1)\).
3. **Calculating Result**: The value \(l\) is computed as \(n - \text{highest}\). The result is derived using the formula \(2l + 1\), which efficiently determines the last remaining person's position without simulating each elimination step.
4. **Output**: The result is printed, which is the number of the last person standing in the circle.

This approach efficiently solves the problem in logarithmic time relative to `n`, making it suitable for large values of `n` up to \(10^6\). The use of bit manipulation ensures optimal performance and correctness.
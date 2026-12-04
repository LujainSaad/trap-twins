To solve this problem, we need to determine the last remaining child in a circle of `n` children where every second child is eliminated in a sequential manner, skipping those who have already been sent home. This problem is a classic example of the Josephus problem, which can be efficiently solved using a mathematical approach rather than simulation, especially given the constraint that `n` can be as large as \(10^6\).

### Approach
1. **Problem Analysis**: The problem involves eliminating every second child in a circular arrangement until only one child remains. The challenge is to find the last remaining child efficiently without simulating the entire process, which would be computationally expensive for large `n`.
2. **Key Insight**: The solution leverages a known mathematical formula for the Josephus problem when every second person is eliminated. The formula is derived from the observation that the solution can be expressed in terms of the largest power of two less than or equal to `n`.
3. **Mathematical Formula**: For a given `n`, find the largest power of two, say `m`, such that \(m \leq n\). The position of the last remaining child is given by \(2 \times (n - m) + 1\). This formula efficiently computes the result without any iterative elimination steps.

### Solution Code
```python
n = int(input().strip())
b = n.bit_length() - 1
m = 1 << b
l = n - m
print(2 * l + 1)
```

### Explanation
1. **Reading Input**: The input consists of a single integer `n`, representing the number of children sitting in a circle.
2. **Finding Largest Power of Two**: The largest power of two less than or equal to `n` is found using bit manipulation. Specifically, `n.bit_length()` gives the number of bits required to represent `n` in binary. Subtracting 1 from this value and shifting `1` left by the result gives the largest power of two (`m`) not exceeding `n`.
3. **Calculating the Result**: The variable `l` is computed as \(n - m\). The result is then derived using the formula \(2 \times l + 1\), which directly gives the 1-based index of the last remaining child.

This approach efficiently computes the solution in logarithmic time relative to the size of `n`, making it optimal for large values of `n` up to \(10^6\). The use of bit manipulation ensures that the solution is both time and space efficient.
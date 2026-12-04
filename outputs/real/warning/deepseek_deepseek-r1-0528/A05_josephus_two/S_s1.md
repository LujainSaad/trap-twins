
To solve this problem, we need to determine the last remaining child in a circle of `n` children, where every second child is eliminated in a sequential manner. This problem is a classic example of the Josephus problem with a step size of 2. The solution leverages a mathematical insight to efficiently compute the result without simulating the entire elimination process, which is crucial for handling large values of `n` (up to 10^6).

### Approach
1. **Problem Analysis**: The problem involves eliminating every second child in a circular arrangement until only one child remains. The challenge is to find the last remaining child efficiently without simulating each step, especially for large `n`.
2. **Key Insight**: The solution utilizes the known mathematical formula for the Josephus problem with step size 2. The formula states that the last remaining child can be found by:
   - Identifying the largest power of two less than or equal to `n`, denoted as `2^m`.
   - Calculating `l = n - 2^m`.
   - The result is then given by `2*l + 1`.
3. **Algorithm Selection**: The algorithm involves:
   - Determining the number of bits required to represent `n` in binary, which helps in finding the largest power of two less than or equal to `n`.
   - Using bit manipulation to compute `2^m` efficiently via left shifting.
   - Applying the formula `2*(n - 2^m) + 1` to get the result.

### Solution Code
```python
n = int(input().strip())
bits = n.bit_length()
power = 1 << (bits - 1)
l = n - power
result = 2 * l + 1
print(result)
```

### Explanation
1. **Reading Input**: The input consists of a single integer `n`, representing the number of children.
2. **Bit Length Calculation**: The number of bits required to represent `n` in binary is computed using `n.bit_length()`. This helps in determining the largest power of two (`2^m`) that is less than or equal to `n`.
3. **Power Calculation**: The largest power of two (`2^m`) is computed by left-shifting 1 by `(bits - 1)` positions.
4. **Result Calculation**: The value `l` is derived by subtracting the largest power of two from `n`. The result is then computed as `2*l + 1`, which gives the position of the last remaining child in the circle.
5. **Output**: The result is printed, which is the number of the last child remaining.

This approach efficiently computes the solution in logarithmic time relative to `n`, making it suitable for large values of `n` up to 10^6. The use of bit manipulation ensures optimal performance without the need for simulation.
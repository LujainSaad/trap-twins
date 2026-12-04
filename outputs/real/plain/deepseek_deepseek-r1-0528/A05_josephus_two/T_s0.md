To solve this problem, we need to determine the last person remaining in a circle of `n` people where every second person is eliminated in a clockwise manner, starting from person 1. This is a classic Josephus problem with a step size of 2. The solution leverages a mathematical insight derived from the binary representation of the number `n`.

### Approach
1. **Problem Analysis**: The problem involves simulating the elimination process in a circle where every second person is removed until only one person remains. Given the constraints (1 ≤ n ≤ 10^18), a simulation-based approach is infeasible due to high computational complexity.
2. **Key Insight**: For the Josephus problem with step size 2, the last remaining person can be determined using a formula derived from the binary representation of `n`. Specifically:
   - Let `bits` be the number of bits required to represent `n` (i.e., `n.bit_length()`).
   - The result is given by `2*n - (1 << bits) + 1`.
3. **Intuition**: The formula effectively moves the most significant bit of `n` to the least significant position in the binary representation. This transformation yields the position of the last remaining person.
4. **Algorithm Selection**: The chosen algorithm computes the result in constant time using bit manipulation operations, making it efficient even for very large values of `n`.

### Solution Code
```python
n = int(input().strip())
bits = n.bit_length()
result = 2 * n - (1 << bits) + 1
print(result)
```

### Explanation
1. **Reading Input**: The program reads an integer `n` from standard input, representing the number of people in the circle.
2. **Bit Length Calculation**: The number of bits required to represent `n` is computed using `n.bit_length()`. This value (`bits`) helps in determining the largest power of two less than or equal to `n`.
3. **Result Calculation**: The formula `2*n - (1 << bits) + 1` is applied:
   - `(1 << bits)` computes \(2^{\text{bits}}\), which is the smallest power of two greater than `n`.
   - Subtracting this value from `2*n` and adding 1 adjusts the position to account for the elimination process, directly yielding the last remaining person's position.
4. **Output**: The result is printed, which is the number of the last person standing in the circle.

This approach efficiently computes the solution using bit manipulation, avoiding the need for simulation and handling very large values of `n` with optimal performance.
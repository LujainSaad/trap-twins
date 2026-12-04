To solve this problem, we need to determine the last person remaining in a circle of `n` people where every second person is eliminated in a clockwise manner, starting from person 1. This problem is a variation of the well-known Josephus problem with a step size of 2. The challenge is to find an efficient solution that works for very large values of `n` (up to \(10^{18}\)).

### Approach
1. **Problem Analysis**: The problem involves simulating the elimination process in a circle where every second person is removed until only one person remains. The key observation here is recognizing the pattern that the solution follows a specific mathematical formula, avoiding the need for a brute-force simulation which would be infeasible for large `n`.

2. **Key Insight**: The solution leverages the observation that the last remaining person can be determined using the formula \(2l + 1\), where \(l = n - 2^m\). Here, \(2^m\) is the largest power of 2 that is less than or equal to `n`. This formula efficiently computes the result without simulating each step.

3. **Algorithm Selection**: 
   - **Step 1**: Read the integer `n` from input.
   - **Step 2**: Calculate the largest power of 2 less than or equal to `n`. This is done by determining the bit length of `n` and then computing \(2^m\) where `m` is `bit_length - 1`.
   - **Step 3**: Compute `l` as the difference between `n` and the largest power of 2 found in Step 2.
   - **Step 4**: Apply the formula \(2l + 1\) to find the last remaining person and print the result.

4. **Complexity Analysis**: The algorithm operates in constant time \(O(1)\) for mathematical operations, making it highly efficient even for the upper constraint \(n = 10^{18}\). The bit length calculation and bit shifting operations are computationally inexpensive.

### Solution Code
```python
def main():
    n = int(input().strip())
    m = n.bit_length() - 1
    power = 1 << m
    result = 2 * (n - power) + 1
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The program reads an integer `n` from standard input, which represents the number of people in the circle.
2. **Finding Largest Power of 2**: The largest power of 2 less than or equal to `n` is found by calculating the bit length of `n` (which gives the number of bits required to represent `n` in binary) and then subtracting 1 to get the exponent `m`. The value \(2^m\) is computed using a left shift operation (`1 << m`).
3. **Calculating Result**: The variable `l` is computed as `n - power`. The last remaining person is then determined by the formula \(2l + 1\), which efficiently gives the solution without simulating the elimination process.
4. **Output**: The result is printed, which is the number of the last person remaining in the circle.

This approach efficiently solves the problem by leveraging mathematical insights and bit manipulation, ensuring optimal performance even for very large values of `n`.
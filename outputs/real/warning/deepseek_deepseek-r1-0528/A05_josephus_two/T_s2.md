To solve this problem, we need to determine the last person remaining in a circle of `n` people where every second person is eliminated in a clockwise manner, starting from person 1. This is a classic Josephus problem with a specific elimination step (every second person). The solution leverages a mathematical insight to efficiently compute the result without simulating the entire process, which is crucial given the constraint that `n` can be as large as \(10^{18}\).

### Approach
1. **Problem Analysis**: The problem involves eliminating every second person in a circle until only one remains. The challenge is to find the last remaining person efficiently, especially for very large `n`.
2. **Key Insight**: For the Josephus problem where every second person is eliminated, the solution can be derived using a mathematical formula. The last remaining person is given by \(2l + 1\), where \(l = n - 2^m\). Here, \(2^m\) is the largest power of 2 less than or equal to `n`.
3. **Algorithm Selection**: 
   - Compute the largest power of 2 less than or equal to `n` using bit manipulation. Specifically, the number of bits in `n` minus one gives the exponent \(m\) such that \(2^m\) is the required power.
   - Calculate \(l = n - 2^m\).
   - The result is \(2l + 1\).
4. **Complexity Analysis**: The operations involve counting the bits in `n` (which is \(O(1)\) for integers in Python due to fixed bit-length operations) and simple arithmetic operations. Thus, the solution runs in constant time \(O(1)\), making it efficient even for very large `n`.

### Solution Code
```python
def main():
    n = int(input().strip())
    if n == 0:
        print(0)
    else:
        m = n.bit_length() - 1
        high_power = 1 << m
        l = n - high_power
        print(2 * l + 1)

if __name__ == '__main__':
    main()
```

### Explanation
1. **Reading Input**: The input is read as an integer `n`, representing the number of people in the circle.
2. **Special Case Handling**: Although the problem constraints ensure \(n \geq 1\), a check for \(n = 0\) is included for completeness.
3. **Bit Manipulation**: The largest power of 2 less than or equal to `n` is found by calculating \(2^m\), where \(m\) is the number of bits in `n` minus one. This is efficiently done using bit shifting.
4. **Calculate Result**: The value \(l\) is computed as \(n - 2^m\). The result is then derived using the formula \(2l + 1\), which gives the position of the last remaining person in the circle.
5. **Output**: The result is printed, which is the solution to the problem.

This approach efficiently computes the result using mathematical insights and bit manipulation, ensuring optimal performance even for the upper constraint of \(n = 10^{18}\).
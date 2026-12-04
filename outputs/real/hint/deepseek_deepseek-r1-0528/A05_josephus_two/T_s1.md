To solve this problem, we need to determine the last person remaining in a circle of `n` people where every second person is eliminated in a clockwise manner, starting from person 1. This problem is a variation of the well-known Josephus problem. The challenge is to find an efficient solution, especially since `n` can be as large as \(10^{18}\), which rules out any simulation-based approach.

### Approach
1. **Problem Analysis**: The problem involves eliminating every second person in a circle until only one person remains. The key observation here is recognizing the pattern in the solution, which can be derived using a mathematical formula rather than simulating the elimination process.
2. **Key Insight**: For any number of people `n`, the last remaining person can be determined by the formula \(2 \times k + 1\), where \(k = n - 2^m\). Here, \(2^m\) is the largest power of two that is less than or equal to `n`. The value \(m\) can be found using the bit length of `n`.
3. **Algorithm Selection**: The algorithm involves:
   - Calculating the bit length of `n` to determine \(m\) (where \(m = \text{bit_length} - 1\)).
   - Computing the largest power of two less than or equal to `n` as \(2^m\).
   - Finding \(k\) as the difference between `n` and \(2^m\).
   - Applying the formula \(2 \times k + 1\) to get the result.
4. **Complexity Analysis**: The operations involved (bit length calculation, bit shifting, arithmetic operations) are all constant time \(O(1)\) for integers, making the solution efficient even for very large `n` (up to \(10^{18}\)).

### Solution Code
```python
def main():
    n = int(input().strip())
    bits = n.bit_length()
    largest_power = 1 << (bits - 1)
    k = n - largest_power
    result = 2 * k + 1
    print(result)

if __name__ == '__main__':
    main()
```

### Explanation
1. **Reading Input**: The input consists of a single integer `n`, representing the number of people in the circle.
2. **Bit Length Calculation**: The bit length of `n` gives the number of bits required to represent `n` in binary. For example, if `n` is 5, its binary representation is `101`, which has a bit length of 3.
3. **Largest Power of Two**: The largest power of two less than or equal to `n` is computed as \(1 \ll (\text{bits} - 1)\). For `n = 5`, this is \(1 \ll 2 = 4\).
4. **Calculating `k`**: The value `k` is the difference between `n` and the largest power of two. For `n = 5`, \(k = 5 - 4 = 1\).
5. **Result Calculation**: The result is derived using the formula \(2 \times k + 1\). For `n = 5`, this is \(2 \times 1 + 1 = 3\), which is the correct answer.
6. **Output**: The result is printed as the solution.

This approach efficiently computes the last remaining person by leveraging mathematical insights and bit manipulation, ensuring optimal performance even for very large values of `n`.
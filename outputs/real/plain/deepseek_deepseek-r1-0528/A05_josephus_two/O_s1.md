To solve this problem, we need to determine the last person remaining in a circle of `n` people where every second person is eliminated in a clockwise manner, starting from person 1. This is a classic Josephus problem with a step size of 2. The solution involves leveraging a mathematical formula derived from the properties of binary numbers and powers of two.

### Approach
1. **Problem Analysis**: The problem involves simulating the elimination process in a circle of `n` people. However, a direct simulation is inefficient for large `n` (up to 10^6). Instead, we use a mathematical insight to compute the result efficiently.
2. **Key Insight**: The solution can be derived by expressing `n` as the sum of the largest power of two less than or equal to `n` (denoted as `2^m`) and a remainder `l` (i.e., `n = 2^m + l`). The last remaining person is then given by `2*l + 1`.
3. **Algorithm Selection**: 
   - Find the largest power of two (`2^m`) that is less than or equal to `n`. This can be efficiently determined using the bit length of `n`.
   - Compute the remainder `l = n - 2^m`.
   - The result is `2*l + 1`.

### Solution Code
```python
def main():
    n = int(input().strip())
    if n == 1:
        print(1)
    else:
        bits = n.bit_length()
        power = 1 << (bits - 1)
        l = n - power
        print(2 * l + 1)

if __name__ == '__main__':
    main()
```

### Explanation
1. **Reading Input**: The program reads an integer `n` from standard input, representing the number of people in the circle.
2. **Special Case Handling**: If `n` is 1, the result is trivially 1 since there's only one person.
3. **Finding Largest Power of Two**: The bit length of `n` is used to compute the largest power of two (`2^m`) that is less than or equal to `n`. For example, if `n` is 5, its binary representation is `101` (3 bits), so the largest power of two is `2^(3-1) = 4`.
4. **Computing Remainder**: The remainder `l` is calculated as `n - 2^m`. For `n = 5`, `l = 5 - 4 = 1`.
5. **Result Calculation**: The last remaining person is given by `2*l + 1`. For `n = 5`, this is `2*1 + 1 = 3`, which matches the example.

This approach efficiently computes the result in constant time using bit manipulation, making it suitable for large values of `n` up to 10^6.
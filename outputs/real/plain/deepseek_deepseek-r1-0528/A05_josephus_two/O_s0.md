To solve this problem, we need to determine the last person standing in a circle of `n` people where every second person is eliminated in a clockwise manner, starting from person 1. This is a classic Josephus problem with a specific elimination step (every second person). The solution leverages a mathematical insight derived from the properties of powers of two.

### Approach
1. **Problem Analysis**: The problem involves simulating the elimination process in a circle where every second person is removed until only one person remains. The challenge is to find an efficient solution, especially since `n` can be as large as \(10^6\).
2. **Key Insight**: The solution can be derived using a mathematical formula based on the largest power of two less than or equal to `n`. Specifically:
   - Find the largest power of two, \(2^a\), such that \(2^a \leq n\).
   - Calculate \(l = n - 2^a\).
   - The last remaining person is \(2l + 1\).
3. **Algorithm Selection**: The algorithm involves:
   - Determining the highest power of two less than or equal to `n` using bit manipulation. This is efficiently done by calculating the bit length of `n` and shifting bits.
   - Applying the formula \(2l + 1\) to compute the result, where \(l\) is the difference between `n` and the largest power of two found.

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
        ans = 2 * l + 1
        print(ans)

if __name__ == '__main__':
    main()
```

### Explanation
1. **Reading Input**: The program reads an integer `n` which represents the number of people in the circle.
2. **Special Case Handling**: If `n` is 1, the result is trivially 1 since there's only one person.
3. **Finding Largest Power of Two**: For `n > 1`, the program calculates the largest power of two less than or equal to `n`:
   - `n.bit_length()` gives the number of bits required to represent `n` in binary.
   - Shifting `1` left by `(bits - 1)` positions yields the largest power of two \(2^a\) such that \(2^a \leq n\).
4. **Computing Result**: The difference `l = n - power` is used in the formula \(2l + 1\) to find the last remaining person. This formula efficiently narrows down the solution without simulating each elimination step.
5. **Output**: The result is printed, which is the number of the last person standing.

This approach efficiently solves the problem in logarithmic time relative to `n`, making it suitable for large inputs up to \(10^6\). The use of bit manipulation ensures optimal performance without the overhead of iterative simulations.
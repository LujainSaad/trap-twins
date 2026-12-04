To solve the problem of finding the last person standing in a circle where every second person is eliminated, we can leverage a mathematical approach based on the properties of powers of two.

The problem can be understood through the Josephus problem, specifically the case where every second person is eliminated. The solution can be derived using the following steps:

1. **Understanding the Pattern**: The last person standing can be determined using the largest power of 2 less than or equal to `n`. If `n` is expressed as `n = 2^m + l`, where `l` is the remainder when `n` is subtracted by the largest power of 2 less than or equal to `n`, the last person standing can be calculated as:
   \[
   \text{last\_person} = 2 \times l + 1
   \]

2. **Finding the Largest Power of 2**: This can be efficiently computed using bit manipulation. The largest power of 2 less than or equal to `n` can be found using:
   \[
   \text{largest\_power\_of\_2} = 1 << (n.bit\_length() - 1)
   \]
   where `n.bit_length()` gives the number of bits required to represent `n` in binary.

3. **Implementation**: The implementation reads the input, computes the last person standing using the derived formula, and prints the result.

Here is the complete Python program:

```python
def last_one_standing(n):
    if n == 1:
        return 1
    largest_power_of_2 = 1 << (n.bit_length() - 1)
    l = n - largest_power_of_2
    return 2 * l + 1

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    n = int(input().strip())
    print(last_one_standing(n))
```

### Explanation of the Code:
- The function `last_one_standing(n)` computes the last person standing based on the derived formula.
- It first checks if `n` is 1, in which case the last person is obviously 1.
- It calculates the largest power of 2 less than or equal to `n` using bit manipulation.
- It computes `l` as the difference between `n` and this largest power of 2.
- Finally, it returns the result using the formula `2 * l + 1`.
- The main block reads input from standard input, processes it, and prints the result.

This solution is efficient and works well within the constraints provided (up to \(10^{18}\)).
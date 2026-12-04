
To solve this problem, we need to determine the last remaining child in a circle of `n` children where every second child is eliminated in a sequential manner. This problem is a classic example of the Josephus problem with a step size of 2. The solution involves leveraging a mathematical approach to efficiently compute the last remaining child without simulating the entire elimination process, which is crucial given the constraint that `n` can be as large as \(10^6\).

### Approach
1. **Problem Analysis**: The problem involves children arranged in a circle, numbered from 1 to `n` clockwise. The elimination process starts at child 1, skips the next child, and eliminates the following child. This process repeats, ignoring already eliminated children, until only one child remains. The challenge is to find this last child efficiently.
2. **Key Insight**: The solution to the Josephus problem for step size 2 can be derived using a mathematical formula. The last remaining child is given by \(2l + 1\), where \(l = n - 2^m\) and \(2^m\) is the largest power of 2 less than or equal to `n`.
3. **Algorithm Selection**: 
   - Compute the largest power of 2 that is less than or equal to `n`. This can be efficiently found using bit manipulation by determining the number of bits in `n` and shifting 1 left by (number of bits - 1) positions.
   - Calculate the remainder \(l\) as \(n - 2^m\).
   - The result is \(2l + 1\), which gives the number of the last remaining child.

### Solution Code
```python
def main():
    n = int(input().strip())
    highest_power = 1 << (n.bit_length() - 1)
    remainder = n - highest_power
    ans = 2 * remainder + 1
    print(ans)

if __name__ == '__main__':
    main()
```

### Explanation
1. **Reading Input**: The program reads an integer `n` from standard input, representing the number of children.
2. **Finding Highest Power of 2**: The largest power of 2 less than or equal to `n` is found using bit manipulation. Specifically, `n.bit_length()` gives the number of bits required to represent `n` in binary. Shifting 1 left by `(bit_length - 1)` positions yields the highest power of 2.
3. **Calculating Remainder**: The remainder \(l\) is computed as \(n - 2^m\), where \(2^m\) is the highest power of 2 found in the previous step.
4. **Computing Result**: The result is derived using the formula \(2l + 1\), which directly gives the number of the last remaining child.
5. **Output**: The result is printed to standard output.

This approach efficiently computes the solution in logarithmic time relative to `n`, making it suitable for large values of `n` up to \(10^6\). The use of bit manipulation ensures optimal performance without the need for simulation.
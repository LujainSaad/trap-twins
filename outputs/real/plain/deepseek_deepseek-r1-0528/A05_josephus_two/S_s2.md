To solve this problem, we need to determine the last remaining child in a circle of `n` children where every second child is sent home in a sequential manner. The process involves starting at the first child, skipping the next child, and sending the following child home, repeating this process while ignoring children who have already been sent home. The challenge is to efficiently compute the last remaining child without simulating the entire process, especially given the constraint that `n` can be as large as \(10^6\).

### Approach
The problem is a classic example of the Josephus problem, where every second person in a circle is eliminated until only one remains. The solution leverages a mathematical insight to avoid the simulation of each step, which would be computationally expensive for large `n`.

1. **Problem Analysis**: The key observation is recognizing that the problem can be reduced using a known formula for the Josephus problem with step 2. The solution involves expressing `n` as \(2^m + l\), where \(2^m\) is the largest power of 2 less than or equal to `n`, and `l` is the remainder. The last remaining child is then given by \(2l + 1\).

2. **Insight**: The formula \(2l + 1\) efficiently computes the position of the last remaining child by leveraging properties of binary representations and powers of two. This approach transforms the problem into a constant-time calculation once the largest power of two is determined.

3. **Algorithm Selection**: The algorithm involves:
   - Finding the largest power of two \(2^m\) such that \(2^m \leq n\).
   - Calculating the remainder \(l = n - 2^m\).
   - Applying the formula \(2l + 1\) to get the result.

4. **Complexity Analysis**: The time complexity is \(O(1)\) for the mathematical operations, as determining the largest power of two can be done using bit manipulation (specifically, the bit length of `n`), which is efficient even for large `n`.

### Solution Code
```python
def main():
    n = int(input().strip())
    m = 1 << (n.bit_length() - 1)
    l = n - m
    result = 2 * l + 1
    print(result)

if __name__ == '__main__':
    main()
```

### Explanation
1. **Reading Input**: The program reads an integer `n` from standard input, representing the number of children.
2. **Finding Largest Power of Two**: The largest power of two \(2^m\) that is less than or equal to `n` is found using bit manipulation. Specifically, `n.bit_length()` gives the number of bits required to represent `n`, and shifting `1` left by `(bit_length - 1)` positions yields \(2^m\).
3. **Calculating Remainder**: The remainder `l` is computed as \(n - 2^m\).
4. **Computing Result**: The result is derived using the formula \(2l + 1\), which directly gives the 1-based index of the last remaining child.
5. **Output**: The result is printed to standard output.

This approach efficiently solves the problem by leveraging mathematical properties, avoiding the need for simulation and ensuring optimal performance even for large values of `n`.
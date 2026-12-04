
To solve this problem, we need to determine the last remaining child in a circle of `n` children where every second child is eliminated in a sequential manner. The problem is a classic example of the Josephus problem, which can be efficiently solved using a mathematical approach rather than simulation, especially given the constraint that `n` can be as large as \(10^6\).

### Approach
1. **Problem Analysis**: The problem involves eliminating every second remaining child in a circle until only one child remains. The challenge is to compute the last remaining child efficiently without simulating each step, which would be computationally expensive for large `n`.
2. **Key Insight**: The solution leverages the known mathematical solution for the Josephus problem when every second person is eliminated. The solution involves expressing `n` in the form \(2^m + l\), where \(2^m\) is the largest power of two less than or equal to `n`. The last remaining child is then given by \(2l + 1\).
3. **Algorithm Selection**: 
   - Find the largest power of two less than or equal to `n` using bit manipulation. Specifically, compute \(2^m\) where \(m\) is the number of bits in `n` minus one.
   - Compute `l` as \(n - 2^m\).
   - The result is \(2l + 1\).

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
1. **Reading Input**: The program reads an integer `n` from standard input, representing the number of children.
2. **Special Case Handling**: If `n` is 1, the result is trivially 1 since only one child is present.
3. **Bit Manipulation**: For `n > 1`, the program calculates the largest power of two less than or equal to `n` by determining the number of bits in `n` (using `bit_length()`) and shifting 1 left by (number of bits - 1) positions. This gives \(2^m\).
4. **Compute Result**: The value `l` is computed as \(n - 2^m\). The result is then \(2l + 1\), which is printed as the last remaining child.

This approach efficiently computes the solution using bit manipulation and mathematical insight, ensuring optimal performance even for large values of `n`.
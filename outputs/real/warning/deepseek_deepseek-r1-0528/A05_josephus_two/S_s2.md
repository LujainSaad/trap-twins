To solve this problem, we need to determine the last remaining child in a circle of `n` children where every second child is sent home in a sequential manner. The process involves starting at the first child, skipping the next child, and sending the following child home. This process repeats, ignoring children who have already been sent home, until only one child remains.

### Approach
The problem is a classic example of the Josephus problem with a step size of 2. The solution leverages a well-known mathematical approach to efficiently compute the last remaining child without simulating each step, which is crucial for handling large values of `n` (up to \(10^6\)).

1. **Problem Analysis**: The problem involves eliminating every second child in a circular arrangement. The key observation is recognizing the pattern in the solution, which can be derived using the properties of binary numbers.
2. **Insight**: For the Josephus problem with step size 2, the last remaining position can be calculated using the formula \(2 \times (n - 2^{\lfloor \log_2 n \rfloor}) + 1\). Here, \(2^{\lfloor \log_2 n \rfloor}\) is the largest power of 2 less than or equal to `n`.
3. **Algorithm Selection**: The algorithm involves:
   - Finding the largest power of 2 that is less than or equal to `n`.
   - Applying the formula to compute the last remaining child's position.
4. **Complexity Analysis**: The algorithm runs in \(O(1)\) time for each query after determining the largest power of 2, which is efficiently found using bit manipulation (specifically, `n.bit_length()`).

### Solution Code
```python
def main():
    n = int(input().strip())
    if n == 1:
        print(1)
    else:
        m = 1 << (n.bit_length() - 1)
        ans = 2 * (n - m) + 1
        print(ans)

if __name__ == '__main__':
    main()
```

### Explanation
1. **Reading Input**: The input consists of a single integer `n`, representing the number of children.
2. **Special Case Handling**: If `n` is 1, the only child is the last remaining, so the output is 1.
3. **Finding Largest Power of 2**: The largest power of 2 less than or equal to `n` is found using bit manipulation. Specifically, `n.bit_length()` gives the number of bits required to represent `n`, and shifting 1 left by `(n.bit_length() - 1)` positions yields the largest power of 2 not exceeding `n`.
4. **Computing the Result**: The formula \(2 \times (n - m) + 1\) is applied, where `m` is the largest power of 2 found. This formula efficiently computes the 1-based index of the last remaining child.
5. **Output the Result**: The result is printed, which is the number of the last child remaining.

This approach efficiently solves the problem by leveraging mathematical insights and bit manipulation, ensuring optimal performance even for large values of `n`.
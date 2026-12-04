To solve this problem, we need to determine the last person remaining in a circle of `n` people where every second person is eliminated in a sequential manner. The solution leverages the properties of the Josephus problem for the specific case where every second person is eliminated (k=2). The key insight is recognizing the pattern that the solution can be derived using a mathematical formula based on the highest power of two less than or equal to `n`.

### Approach
1. **Problem Analysis**: The problem involves simulating the elimination process in a circle where every second person is removed until only one person remains. The challenge is to efficiently compute the last remaining person for very large `n` (up to \(10^{18}\)) without simulating each step, which would be computationally infeasible.
2. **Key Insight**: For the Josephus problem with `k=2`, the last remaining person can be found using the formula:
   \[
   \text{ans} = 2 \times (n - 2^{\lfloor \log_2 n \rfloor}) + 1
   \]
   Here, \(2^{\lfloor \log_2 n \rfloor}\) is the largest power of two less than or equal to `n`.
3. **Algorithm Selection**: The algorithm involves:
   - Calculating the number of bits required to represent `n` in binary, which gives \(\lfloor \log_2 n \rfloor + 1\).
   - Determining the largest power of two less than or equal to `n` by left-shifting 1 by \((\text{bits} - 1)\).
   - Applying the formula to compute the last remaining person.

### Solution Code
```python
n = int(input().strip())
if n == 1:
    print(1)
else:
    bits = n.bit_length()
    m = 1 << (bits - 1)
    ans = 2 * (n - m) + 1
    print(ans)
```

### Explanation
1. **Reading Input**: The input consists of a single integer `n` representing the number of people in the circle.
2. **Special Case Handling**: If `n` is 1, the output is trivially 1 since only one person is present.
3. **Bit Manipulation**:
   - `n.bit_length()` returns the number of bits required to represent `n` in binary. For example, if `n` is 5, `bit_length` is 3.
   - The largest power of two less than or equal to `n` is computed as `1 << (bits - 1)`. For `n=5`, this is `1 << 2` which is 4.
4. **Applying Formula**: The result is calculated using the formula \(2 \times (n - m) + 1\), where `m` is the largest power of two. For `n=5`, this gives \(2 \times (5 - 4) + 1 = 3\).
5. **Output**: The result is printed, which is the number of the last person remaining in the circle.

This approach efficiently computes the solution in logarithmic time relative to `n`, making it suitable for very large values of `n`.
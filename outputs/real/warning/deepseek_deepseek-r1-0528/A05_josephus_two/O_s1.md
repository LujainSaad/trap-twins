To solve this problem, we need to determine the last person remaining in a circle of `n` people where every second person is eliminated in a clockwise manner until only one person remains. This problem is a classic example of the Josephus problem with a specific elimination step (every second person).

### Approach
1. **Problem Analysis**: The problem involves simulating the elimination process in a circle. However, a direct simulation for large `n` (up to \(10^6\)) would be inefficient. Instead, we leverage a known mathematical solution for the Josephus problem when every second person is eliminated.
2. **Key Insight**: The solution can be derived using a closed-form formula. For a given `n`, the last remaining person is \(2l + 1\), where \(l = n - 2^m\) and \(2^m\) is the largest power of 2 less than or equal to `n`.
3. **Algorithm Selection**: 
   - Compute the largest power of 2 less than or equal to `n` using bit manipulation. Specifically, we find \(2^m\) where \(m = \text{bit_length}(n) - 1\).
   - Calculate \(l = n - 2^m\).
   - The result is \(2l + 1\).
4. **Complexity Analysis**: The operations involve bit manipulation and arithmetic calculations, all of which run in constant time \(O(1)\) for any given `n`. This makes the solution highly efficient even for the upper constraint \(n = 10^6\).

### Solution Code
```python
n = int(input().strip())
bits = n.bit_length()
power = 1 << (bits - 1)
l = n - power
ans = 2 * l + 1
print(ans)
```

### Explanation
1. **Reading Input**: The input consists of a single integer `n`, representing the number of people in the circle.
2. **Finding Largest Power of 2**: Using `n.bit_length()`, we determine the number of bits required to represent `n`. The largest power of 2 less than or equal to `n` is then \(2^{\text{bits} - 1}\), computed efficiently with a bit shift (`1 << (bits - 1)`).
3. **Calculating Offset**: The difference `l = n - power` gives the offset from the largest power of 2.
4. **Computing Result**: The last remaining person is found using the formula \(2l + 1\), which efficiently maps the problem solution based on the derived offset.
5. **Output**: The result is printed, which is the number of the last person standing in the circle.

This approach efficiently leverages mathematical insights to solve the problem without simulation, ensuring optimal performance even for large values of `n`.
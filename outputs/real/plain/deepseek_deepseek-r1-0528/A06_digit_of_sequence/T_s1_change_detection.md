This problem is indeed a well-known one, often referred to as **"Nth Digit"** (LeetCode #400) or **"Digit in the Infinite Sequence"**. The core task—finding the nth digit in the infinite concatenation of positive integers—is identical to these classic problems.

### Key Differences:
1. **Constraint Scaling**:
   - **Well-known version**: Typically handles `n` up to `2³¹ - 1` (≈ 2 billion).
   - **This version**: Handles `n` up to `10¹⁸` (1 quintillion), requiring efficient logarithmic-time grouping.

2. **Algorithmic Focus**:
   - The well-known version often uses the same grouping-by-digit-length approach.
   - This version emphasizes handling the extreme upper bound (`10¹⁸`) without performance degradation, leveraging the logarithmic nature of digit groups.

### Solution Code
```python
def main():
    n = int(input().strip())
    k = 1
    while n > 9 * (10 ** (k-1)) * k:
        n -= 9 * (10 ** (k-1)) * k
        k += 1
        
    start = 10 ** (k-1)
    num_index = (n - 1) // k
    num = start + num_index
    digit_index = (n - 1) % k
    print(str(num)[digit_index])

if __name__ == '__main__':
    main()
```

### Explanation
1. **Group Identification**:
   - **1-digit numbers (1-9)**: 9 numbers × 1 digit = 9 total digits.
   - **2-digit numbers (10-99)**: 90 numbers × 2 digits = 180 total digits.
   - **k-digit numbers**: `9 × 10^(k-1) × k` total digits.
   - Subtract each group's digit count from `n` until `n` falls within the current group `k`.

2. **Number Calculation**:
   - The starting number in group `k` is `10^(k-1)`.
   - The offset within the group is `(n-1) // k`, giving the specific number as `start + offset`.

3. **Digit Extraction**:
   - The exact digit is at position `(n-1) % k` in the string representation of the identified number.

This approach efficiently handles `n` up to `10¹⁸` by leveraging digit-length groups, ensuring logarithmic-time complexity.
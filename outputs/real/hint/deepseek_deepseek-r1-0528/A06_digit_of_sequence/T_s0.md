To solve this problem, we need to find the digit at a specific position in an infinite sequence formed by concatenating all positive integers. The sequence starts as 123456789101112131415... and continues indefinitely. Given a position `n` (1-based index), we need to determine the digit located at that position efficiently, especially since `n` can be as large as \(10^{18}\).

### Approach
1. **Problem Analysis**: The sequence is constructed by writing all positive integers in order without any separators. The challenge is to efficiently locate the digit at the nth position without generating the entire sequence, which is infeasible for very large `n`.

2. **Key Insight**: The sequence can be divided into segments where each segment contains numbers with the same number of digits:
   - **1-digit numbers**: 1 to 9 (9 numbers, 9 digits)
   - **2-digit numbers**: 10 to 99 (90 numbers, 180 digits)
   - **3-digit numbers**: 100 to 999 (900 numbers, 2700 digits)
   - and so on.

3. **Algorithm Selection**:
   - **Step 1**: Determine which segment (k-digit numbers) the nth digit falls into. This involves iterating through segments until the cumulative digits of segments up to k-1 digits is less than `n`, but the cumulative digits including the k-digit segment cover `n`.
   - **Step 2**: Once the segment is identified, compute the exact number within that segment which contains the nth digit. This is done by:
     - Calculating the remaining digits after accounting for all previous segments.
     - Determining the specific number in the segment by dividing the remaining digits by the number of digits per number (k).
     - Finding the exact digit within the identified number by using modulo operation.

4. **Complexity Analysis**: The loop to determine the segment runs in \(O(\log_{10} n)\) time because the number of digits in numbers increases logarithmically. The subsequent operations are constant time, making the overall complexity \(O(\log n)\), which is efficient even for \(n = 10^{18}\).

### Solution Code
```python
def main():
    n = int(input().strip())
    k = 1
    total_digits = 0
    while True:
        segment_digits = 9 * (10 ** (k - 1)) * k
        if n <= total_digits + segment_digits:
            break
        total_digits += segment_digits
        k += 1
    
    remaining = n - total_digits
    start = 10 ** (k - 1)
    num_index = (remaining - 1) // k
    digit_in_num = (remaining - 1) % k
    current_number = start + num_index
    digit = str(current_number)[digit_in_num]
    print(digit)

if __name__ == '__main__':
    main()
```

### Explanation
1. **Reading Input**: The input is read as an integer `n`, representing the position of the digit to find.
2. **Segment Identification**: The loop calculates the total digits contributed by each segment (1-digit, 2-digit, etc.) until the cumulative digits exceed `n`. This identifies the segment `k` where the nth digit resides.
3. **Position Calculation**: 
   - `remaining` is the position within the current segment.
   - `start` is the first number in the current segment (e.g., 10 for 2-digit numbers).
   - `num_index` determines how many numbers into the segment the digit is located.
   - `digit_in_num` finds the exact digit within the identified number.
4. **Output**: The digit at the computed position in the identified number is printed.

This approach efficiently narrows down the search space using mathematical segmentation and direct computation, avoiding the need for brute-force generation of the sequence.
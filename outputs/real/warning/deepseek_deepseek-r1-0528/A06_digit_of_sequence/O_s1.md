
To solve this problem, we need to find the digit at a specific position in an infinite string formed by concatenating all positive integers in order. The challenge is to efficiently determine the digit without constructing the entire string, especially since the position can be as large as 1,000,000.

### Approach
1. **Problem Analysis**: The infinite string is created by writing positive integers sequentially without any spaces. For example, the string starts as "123456789101112131415...". The task is to find the digit at a given position `n` (1-based index).

2. **Key Insight**: The sequence can be divided into segments based on the number of digits in the numbers:
   - **1-digit numbers**: 1 to 9 (9 numbers, 9 digits)
   - **2-digit numbers**: 10 to 99 (90 numbers, 180 digits)
   - **3-digit numbers**: 100 to 999 (900 numbers, 2700 digits)
   - and so on.

3. **Algorithm Selection**:
   - **Step 1**: Determine which segment (numbers with `d` digits) the `n`-th digit falls into. This involves iteratively subtracting the total digits of each segment from `n` until the remaining `n` fits within the current segment.
   - **Step 2**: Once the segment is identified, compute the specific number within that segment which contains the `n`-th digit. This is done by dividing the remaining `n` by the number of digits per number (`d`).
   - **Step 3**: Extract the exact digit from the identified number by using the remainder from the division in Step 2.

### Solution Code
```python
def main():
    n = int(input().strip())
    d = 1
    while n > 9 * (10 ** (d - 1)) * d:
        n -= 9 * (10 ** (d - 1)) * d
        d += 1
    
    start = 10 ** (d - 1)
    num_index = (n - 1) // d
    digit_index = (n - 1) % d
    number = start + num_index
    print(str(number)[digit_index])

if __name__ == '__main__':
    main()
```

### Explanation
1. **Reading Input**: The program reads the integer `n` which represents the position of the digit we need to find.
2. **Segment Identification**: The loop iterates over possible digit lengths (`d`). For each `d`, it checks if `n` is larger than the total digits contributed by all numbers with `d` digits. If so, it subtracts those digits from `n` and moves to the next segment (incrementing `d`).
3. **Finding the Number**: After identifying the correct segment, the starting number of this segment is `10^(d-1)`. The specific number containing the `n`-th digit is found by `start + (n-1) // d`.
4. **Extracting the Digit**: The exact digit within the identified number is determined by the remainder `(n-1) % d`, which gives the position within the string representation of the number.

This approach efficiently narrows down the search to the relevant segment and number, avoiding the need to construct the entire sequence, thus optimizing both time and space complexity. The algorithm runs in O(log n) time due to the logarithmic growth in the number of segments.
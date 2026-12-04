To solve this problem, we need to determine the nth digit in an infinitely long tape formed by concatenating the natural numbers (1, 2, 3, ...) without any separators. The challenge is to efficiently find the nth digit without generating the entire sequence, especially since n can be as large as 1,000,000.

### Approach
1. **Problem Analysis**: The sequence starts as "123456789101112131415...". The task is to find the nth digit in this sequence. Directly generating the sequence up to n is infeasible for large n due to time and space constraints.
2. **Key Insight**: The sequence can be divided into segments where each segment contains numbers with the same number of digits:
   - 1-digit numbers (1-9): 9 numbers, contributing 9 digits.
   - 2-digit numbers (10-99): 90 numbers, contributing 180 digits.
   - 3-digit numbers (100-999): 900 numbers, contributing 2700 digits, and so on.
3. **Algorithm Selection**:
   - **Step 1**: Determine which segment (k-digit numbers) contains the nth digit. This involves iterating through segments, accumulating the total digits from previous segments, and checking if the nth digit falls within the current segment.
   - **Step 2**: Once the segment is identified, compute the exact number within the segment that contains the nth digit. This is done by calculating the offset within the segment and determining how many complete numbers fit into this offset.
   - **Step 3**: Extract the specific digit from the identified number by converting the number to a string and accessing the appropriate character.

### Solution Code
```python
def main():
    n = int(input().strip())
    
    k = 1
    digits_so_far = 0
    low = 1
    
    while True:
        high = low * 10 - 1
        count_numbers = high - low + 1
        total_in_group = count_numbers * k
        
        if n <= digits_so_far + total_in_group:
            offset = n - digits_so_far
            num = low + (offset - 1) // k
            s = str(num)
            idx_in_num = (offset - 1) % k
            print(s[idx_in_num])
            break
            
        digits_so_far += total_in_group
        low = low * 10
        k += 1

if __name__ == '__main__':
    main()
```

### Explanation
1. **Initialization**: The variables `k` (current digit length group), `digits_so_far` (total digits processed so far), and `low` (starting number of the current group) are initialized.
2. **Segment Identification**: For each segment (1-digit, 2-digit, etc.):
   - Calculate `high` (the last number in the current segment).
   - Determine the total digits in the current segment (`total_in_group`).
   - Check if the nth digit is within this segment by comparing `n` with `digits_so_far + total_in_group`.
3. **Digit Extraction**:
   - If the nth digit is in the current segment, compute the offset within the segment.
   - Identify the specific number containing the nth digit by dividing the offset by the digit length (`k`).
   - Convert the identified number to a string and extract the exact digit using the remainder of the division (modulo operation).
4. **Update and Loop**: If the nth digit is not in the current segment, update `digits_so_far` with the total digits of the current segment, move `low` to the start of the next segment, increment `k`, and repeat the process.

This approach efficiently narrows down the search to the relevant segment and number, avoiding the need to generate the entire sequence, thus optimizing both time and space complexity. The algorithm handles the largest possible input (n = 1,000,000) in logarithmic time relative to the number of digits in the largest number considered.
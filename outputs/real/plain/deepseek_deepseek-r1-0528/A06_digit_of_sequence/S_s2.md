To solve this problem, we need to determine the last digit on a piece of tape that contains the sequence of house numbers printed consecutively without any separators. The tape is cut after the n-th digit. The solution involves efficiently locating the exact digit in the sequence without generating the entire sequence, which is crucial given the constraint that n can be as large as 1,000,000.

### Approach
1. **Problem Analysis**: The sequence starts as "12345678910111213...". Each number is printed consecutively. The challenge is to find the digit at the n-th position without constructing the entire sequence, which would be computationally infeasible for large n.
2. **Key Insight**: The sequence can be divided into segments where each segment contains numbers with the same number of digits:
   - 1-digit numbers (1-9): 9 numbers, each contributing 1 digit.
   - 2-digit numbers (10-99): 90 numbers, each contributing 2 digits.
   - 3-digit numbers (100-999): 900 numbers, each contributing 3 digits, and so on.
3. **Algorithm Selection**: 
   - **Step 1**: Determine which segment (i.e., numbers with how many digits) the n-th digit falls into by iteratively subtracting the total digits contributed by each segment.
   - **Step 2**: Once the segment is identified, compute the exact number within that segment which contains the n-th digit.
   - **Step 3**: Extract the specific digit from the identified number by converting it to a string and accessing the appropriate character.

### Solution Code
```python
def main():
    n = int(input().strip())
    digits = 1
    start = 1
    count = 9
    
    while n > digits * count:
        n -= digits * count
        digits += 1
        start *= 10
        count *= 10
        
    num = start + (n - 1) // digits
    s = str(num)
    index_in_num = (n - 1) % digits
    print(s[index_in_num])

if __name__ == '__main__':
    main()
```

### Explanation
1. **Initialization**: The variables `digits`, `start`, and `count` are initialized to handle the first segment (1-digit numbers).
2. **Segment Identification**: The loop continues to subtract the total digits of each segment (digits * count) from `n` until `n` falls within the current segment. This updates `digits` (number of digits in the current segment), `start` (first number in the segment), and `count` (number of numbers in the segment).
3. **Number Calculation**: The exact number containing the n-th digit is found by `start + (n - 1) // digits`. Here, `(n - 1) // digits` gives the offset from the start of the segment.
4. **Digit Extraction**: The specific digit within the identified number is obtained by converting the number to a string and accessing the character at the position `(n - 1) % digits`.

This approach efficiently narrows down the search to the relevant segment and number, ensuring optimal performance even for large values of n.
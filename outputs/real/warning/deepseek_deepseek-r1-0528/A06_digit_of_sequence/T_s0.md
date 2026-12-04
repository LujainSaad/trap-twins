To solve this problem, we need to find the digit at a specific position in an infinite sequence formed by concatenating all positive integers. The sequence starts as "123456789101112131415...". The challenge is to efficiently determine the digit at a given position (n) without generating the entire sequence, especially since n can be as large as \(10^{18}\).

### Approach
1. **Problem Analysis**: The sequence is constructed by writing all positive integers in order without any separators. The task is to find the digit at the nth position (1-based index) in this sequence. Given the constraints, a brute-force approach is infeasible.
2. **Key Insight**: The sequence can be divided into blocks where each block contains numbers with the same number of digits:
   - **Block 1**: 1-digit numbers (1 to 9) → 9 numbers × 1 digit = 9 digits.
   - **Block 2**: 2-digit numbers (10 to 99) → 90 numbers × 2 digits = 180 digits.
   - **Block k**: k-digit numbers (\(10^{k-1}\) to \(10^k - 1\)) → \(9 \times 10^{k-1}\) numbers × k digits.
3. **Algorithm Selection**:
   - **Step 1**: Determine which block (k-digit numbers) contains the nth digit by iteratively subtracting the total digits of each block from n until the remaining n falls within the current block.
   - **Step 2**: Once the block is identified, compute the specific number within the block that contains the nth digit. This involves:
     - Calculating the offset within the block (0-based index).
     - Finding the number by dividing the offset by the digit count per number (k) and adding it to the starting number of the block (\(10^{k-1}\)).
     - Extracting the specific digit from the identified number using the remainder of the division (offset modulo k).

### Solution Code
```python
def main():
    n = int(input().strip())
    k = 1
    base = 0
    
    while True:
        block_total = 9 * (10 ** (k - 1)) * k
        if n <= base + block_total:
            break
        base += block_total
        k += 1
        
    offset_in_block = n - base - 1
    num_index = offset_in_block // k
    digit_index = offset_in_block % k
    number = 10 ** (k - 1) + num_index
    digit = str(number)[digit_index]
    print(digit)

if __name__ == '__main__':
    main()
```

### Explanation
1. **Reading Input**: The input is read as an integer `n`, representing the position of the digit to find.
2. **Finding the Block**: The loop iterates through blocks (k = 1, 2, 3, ...), each representing numbers with k digits. For each block, the total digits (`block_total`) is calculated. The loop exits when `n` falls within the current block (i.e., `n <= base + block_total`), where `base` accumulates the total digits from previous blocks.
3. **Locating the Digit**:
   - **Offset Calculation**: The offset within the current block is computed as `offset_in_block = n - base - 1` (0-based index).
   - **Number Identification**: The number containing the nth digit is found by `number = 10^(k-1) + (offset_in_block // k)`, where `offset_in_block // k` gives the count of complete numbers skipped in the block.
   - **Digit Extraction**: The exact digit is the `(offset_in_block % k)`th digit (0-based) in the string representation of `number`.
4. **Output**: The identified digit is printed.

This approach efficiently narrows down the search to the relevant block and number, leveraging mathematical operations to avoid brute-force generation of the sequence, thus handling very large values of `n` effectively.
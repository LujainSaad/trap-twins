To solve this problem, we need to determine the nth digit in a sequence formed by concatenating all positive integers without any separators (i.e., 12345678910111213...). The solution involves identifying the specific digit at the nth position in this sequence.

### Approach
1. **Problem Analysis**: The sequence is constructed by concatenating all positive integers starting from 1. The challenge is to efficiently locate the nth digit in this sequence without generating the entire sequence, especially since n can be as large as 1,000,000.
2. **Key Insight**: The sequence can be divided into blocks where each block consists of numbers with the same number of digits:
   - **Block 1**: Numbers 1 to 9 (each number has 1 digit, total digits = 9).
   - **Block 2**: Numbers 10 to 99 (each number has 2 digits, total digits = 180).
   - **Block 3**: Numbers 100 to 999 (each number has 3 digits, total digits = 2700), and so on.
3. **Algorithm Selection**:
   - **Step 1**: Determine which block the nth digit falls into by iteratively subtracting the total digits of each block from n until the remaining n fits within the current block.
   - **Step 2**: Once the block is identified, compute the specific number within that block which contains the nth digit. This is done by dividing the remaining n by the number of digits per number in the block (k), adjusting for zero-based indexing.
   - **Step 3**: Extract the exact digit from the identified number by using modulo arithmetic to find the digit's position within the number.

### Solution Code
```python
def main():
    n = int(input().strip())
    k = 1
    while n > 9 * (10 ** (k-1)) * k:
        n -= 9 * (10 ** (k-1)) * k
        k += 1
    
    start = 10 ** (k-1)
    num = start + (n - 1) // k
    digit = str(num)[(n - 1) % k]
    print(digit)

if __name__ == '__main__':
    main()
```

### Explanation
1. **Reading Input**: The input is a single integer `n` representing the position of the digit to find.
2. **Finding the Block**: The loop iterates over possible digit lengths (k), starting from 1. For each k, it checks if `n` exceeds the total digits contributed by all numbers with k digits (calculated as `9 * 10^(k-1) * k`). If it does, it subtracts these digits from `n` and increments k to move to the next block.
3. **Locating the Number**: After identifying the correct block (k), the starting number of this block is `10^(k-1)`. The specific number containing the nth digit is found by `start + (n - 1) // k`, where `(n - 1) // k` gives the zero-based index of the number within the block.
4. **Extracting the Digit**: The exact digit within the identified number is at position `(n - 1) % k` (zero-based index). The number is converted to a string to facilitate digit extraction.
5. **Output**: The extracted digit is printed as the result.

This approach efficiently narrows down the search space by leveraging mathematical properties of digit blocks, ensuring optimal performance even for large values of n.
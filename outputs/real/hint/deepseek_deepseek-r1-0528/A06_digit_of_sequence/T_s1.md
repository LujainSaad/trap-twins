To solve this problem, we need to find the digit at a specific position in an infinite string formed by concatenating all positive integers in order without any spaces. The challenge is to efficiently determine the digit when the position can be as large as \(10^{18}\).

### Approach
1. **Problem Analysis**: The infinite string is constructed by writing numbers starting from 1, 2, 3, etc., concatenated together. For example, the string begins as "123456789101112131415...". The task is to find the digit at a given position \(n\) (1-based index).

2. **Key Insight**: The numbers can be grouped into blocks where each block contains numbers with the same number of digits:
   - Block 1: 1-digit numbers (1-9), contributing 9 digits.
   - Block 2: 2-digit numbers (10-99), contributing 180 digits.
   - Block 3: 3-digit numbers (100-999), contributing 2700 digits, and so on.

3. **Algorithm Selection**:
   - **Step 1**: Determine which block the \(n\)-th digit falls into by iteratively subtracting the total digits of each block from \(n\) until \(n\) is within the current block.
   - **Step 2**: Once the block is identified, calculate the specific number within that block which contains the \(n\)-th digit. This involves integer division to find how many numbers into the block the digit is located.
   - **Step 3**: Extract the exact digit from the identified number by using modulo arithmetic to find the digit's position within the number.

4. **Complexity Analysis**: The loop to determine the block runs in \(O(\log_{10} n)\) time because the number of digits in \(n\) is logarithmic. The subsequent operations are constant time, making the overall complexity \(O(\log n)\), which is efficient for \(n\) up to \(10^{18}\).

### Solution Code
```python
def main():
    n = int(input().strip())
    k = 1
    while n > 9 * (10 ** (k - 1)) * k:
        n -= 9 * (10 ** (k - 1)) * k
        k += 1
    
    start = 10 ** (k - 1)
    count = (n - 1) // k
    num = start + count
    digit_index = (n - 1) % k
    s = str(num)
    print(s[digit_index])

if __name__ == '__main__':
    main()
```

### Explanation
1. **Reading Input**: The input is a single integer \(n\) representing the position of the digit to find.
2. **Finding the Block**: The loop subtracts the total digits of each block (1-digit, 2-digit, etc.) from \(n\) until \(n\) falls within the current block \(k\).
3. **Locating the Number**: Within the identified block, the specific number containing the \(n\)-th digit is calculated as `start + count`, where `start` is the first number in the block and `count` is the number of full numbers skipped within the block.
4. **Extracting the Digit**: The exact digit within the identified number is found using `digit_index`, which is the remainder from the division of \((n-1)\) by the number of digits \(k\) in the block. The digit is then printed from the string representation of the number.

This approach efficiently narrows down the search space using mathematical properties of digit blocks, ensuring optimal performance even for very large values of \(n\).
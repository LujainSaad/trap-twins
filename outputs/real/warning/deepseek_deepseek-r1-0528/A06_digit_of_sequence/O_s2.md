To solve this problem, we need to find the digit at a specific position in an infinite sequence formed by concatenating all positive integers. The sequence starts as "123456789101112131415...". The challenge is to efficiently determine the digit at the nth position without generating the entire sequence, especially since n can be as large as 1,000,000.

### Approach
1. **Problem Analysis**: The sequence is constructed by writing all positive integers in order without any separators. The key observation is that numbers can be grouped by their digit lengths:
   - 1-digit numbers (1-9): 9 numbers, contributing 9 digits.
   - 2-digit numbers (10-99): 90 numbers, contributing 180 digits.
   - 3-digit numbers (100-999): 900 numbers, contributing 2700 digits, and so on.
   
2. **Intuition**: For a given position `n`, we first determine which group (1-digit, 2-digit, etc.) the nth digit falls into. This involves subtracting the total digits of each group from `n` until `n` falls within the current group's digit count.

3. **Algorithm Selection**:
   - **Step 1**: Identify the group (digit length) where the nth digit is located by iteratively subtracting the total digits of each group from `n`.
   - **Step 2**: Once the group is identified, compute the specific number within that group which contains the nth digit. This is done by dividing the remaining `n` by the digit length of the group.
   - **Step 3**: Determine the exact digit within the identified number by using modulo operation to find the digit's position in the number.

### Solution Code
```python
def main():
    n = int(input().strip())
    digit_length = 1
    start = 1
    count = 9
    
    while n > digit_length * count:
        n -= digit_length * count
        digit_length += 1
        start *= 10
        count *= 10
        
    skipped = (n - 1) // digit_length
    num = start + skipped
    index_in_num = (n - 1) % digit_length
    digit_str = str(num)
    print(digit_str[index_in_num])

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is a single integer `n` representing the position in the sequence.
2. **Group Identification**: The loop subtracts the total digits of each group (1-digit, 2-digit, etc.) from `n` until `n` falls within the current group's digit count. This helps in identifying the digit length of the numbers in the target group.
3. **Finding the Number**: The number containing the nth digit is calculated by determining how many numbers fit into the remaining `n` digits (`skipped = (n - 1) // digit_length`) and adding this to the starting number of the group (`num = start + skipped`).
4. **Extracting the Digit**: The exact digit within the identified number is found by taking the remainder of `(n - 1)` divided by the digit length (`index_in_num = (n - 1) % digit_length`), which gives the position of the digit in the number. The number is converted to a string to access the digit at the computed position.
5. **Output**: The digit at the computed position is printed.

This approach efficiently narrows down the search space by leveraging the structure of digit groups, making it feasible to handle large values of `n` without generating the entire sequence.
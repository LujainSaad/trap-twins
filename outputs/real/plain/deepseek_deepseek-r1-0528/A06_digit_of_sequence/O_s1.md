To solve this problem, we need to find the digit at a specific position in an infinite string formed by concatenating all positive integers in order. The challenge is to efficiently determine the digit without constructing the entire string, especially since the position can be as large as 1,000,000.

### Approach
1. **Problem Analysis**: The infinite string is created by writing positive integers sequentially without spaces. For example, the string starts as "123456789101112131415...". The task is to find the digit at a given position `n` (1-based index).

2. **Key Insight**: The numbers can be grouped by their digit lengths (1-digit, 2-digits, 3-digits, etc.). Each group contributes a specific number of digits to the string:
   - **Group 1**: Numbers 1 to 9 (9 numbers × 1 digit = 9 digits).
   - **Group 2**: Numbers 10 to 99 (90 numbers × 2 digits = 180 digits).
   - **Group 3**: Numbers 100 to 999 (900 numbers × 3 digits = 2700 digits), and so on.

3. **Algorithm Selection**:
   - **Step 1**: Determine which group the `n`-th digit falls into by iteratively subtracting the total digits of each group from `n` until `n` is within the current group's digit count.
   - **Step 2**: Once the group is identified, compute the specific number within that group which contains the `n`-th digit. This is done by dividing the remaining `n` by the digit length of the group.
   - **Step 3**: Extract the exact digit from the identified number by using modulo arithmetic to find the digit's position within the number.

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
    digit_in_num = (n - 1) % digits
    print(str(num)[digit_in_num])

if __name__ == '__main__':
    main()
```

### Explanation
1. **Reading Input**: The input is a single integer `n` representing the position of the digit to find.
2. **Group Identification**: The loop subtracts the total digits of each group (1-digit, 2-digits, etc.) from `n` until `n` falls within the current group's digit count. This helps identify the group (digit length) where the `n`-th digit is located.
3. **Finding the Number**: The specific number within the identified group is calculated as `start + (n - 1) // digits`, where `start` is the first number in the group.
4. **Extracting the Digit**: The exact digit within the identified number is found using `(n - 1) % digits`, which gives the position of the digit in the number (0-based index). The number is converted to a string to access the digit at the computed position.
5. **Output**: The digit at the computed position is printed.

This approach efficiently narrows down the search space by leveraging the structure of digit groups, making it optimal even for large values of `n` up to 1,000,000.
To solve this problem, we need to find the digit at a specific position in an endless string formed by concatenating all positive integers in order. The challenge is to efficiently determine which digit resides at the given position without constructing the entire string explicitly, especially since the position can be as large as \(10^6\).

### Approach
1. **Problem Analysis**: The endless string is created by writing all positive integers in sequence without any separators. For example, the string starts as "123456789101112131415...". The task is to find the digit at a specific 1-based position in this string.
2. **Key Insight**: The numbers in the string can be grouped by their digit lengths:
   - 1-digit numbers (1-9): 9 numbers, contributing \(9 \times 1 = 9\) digits.
   - 2-digit numbers (10-99): 90 numbers, contributing \(90 \times 2 = 180\) digits.
   - 3-digit numbers (100-999): 900 numbers, contributing \(900 \times 3 = 2700\) digits, and so on.
3. **Algorithm Selection**: 
   - **Step 1**: Determine which group (based on digit length) the target position falls into by successively subtracting the total digits of each group from the position until the remaining position fits within the current group.
   - **Step 2**: Once the group is identified, compute the specific number within that group which contains the target digit. This is done by dividing the remaining position by the digit length of the current group.
   - **Step 3**: Extract the exact digit from the identified number by using modulo arithmetic to find the digit's position within the number.

### Solution Code
```python
def main():
    n = int(input().strip())
    
    current_digits = 1
    start = 1
    count = 9
    
    while n > current_digits * count:
        n -= current_digits * count
        current_digits += 1
        start *= 10
        count *= 10
        
    number = start + (n - 1) // current_digits
    digit_index = (n - 1) % current_digits
    result = str(number)[digit_index]
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read as an integer `n`, representing the 1-based position of the digit we need to find.
2. **Group Identification**: The loop iterates through each group of numbers (1-digit, 2-digit, etc.), subtracting the total digits of each group from `n` until `n` falls within the current group. This helps in identifying the group where the target digit is located.
3. **Number Calculation**: Once the group is identified, the specific number containing the target digit is calculated. The formula `start + (n - 1) // current_digits` determines the exact number within the group.
4. **Digit Extraction**: The exact digit within the identified number is found using `(n - 1) % current_digits`, which gives the position of the digit in the string representation of the number. This digit is then printed as the result.

This approach efficiently narrows down the search space by leveraging the structure of digit groups, making it feasible to handle large values of `n` up to \(10^6\) without excessive computation or memory usage.
To solve the problem of finding the digit at position `n` in the endless sequence of positive integers concatenated together, we need to consider the structure of the sequence and how the digits are distributed among the numbers.

Here's a step-by-step breakdown of the approach:

1. **Understanding the Sequence**: The sequence starts with "1", "2", "3", ..., "9", "10", "11", ..., "99", "100", ..., and so on. The number of digits contributed by numbers increases as the numbers get larger.

2. **Counting Digits**:
   - For 1-digit numbers (1 to 9), there are 9 numbers contributing 9 digits.
   - For 2-digit numbers (10 to 99), there are 90 numbers contributing 180 digits.
   - For 3-digit numbers (100 to 999), there are 900 numbers contributing 2700 digits.
   - This pattern continues for higher digit counts.

3. **Finding the Range**: We need to determine which range of numbers contains the `n`-th digit:
   - Calculate the total number of digits contributed by 1-digit, 2-digit, 3-digit numbers, etc., until the cumulative count exceeds `n`.

4. **Locating the Exact Digit**:
   - Once we find the range, we can determine the specific number that contains the `n`-th digit.
   - Calculate the exact position within that number to extract the digit.

Here is the complete Python program implementing this logic:

```python
def find_digit_at_position(n):
    digit_length = 1
    count_of_numbers = 9
    current_position = 0
    
    # Determine the range of digit lengths
    while n > current_position + digit_length * count_of_numbers:
        current_position += digit_length * count_of_numbers
        digit_length += 1
        count_of_numbers *= 10  # 9, 90, 900, ...
    
    # Now we know that the digit is within the current digit_length
    # Find the exact number that contains the digit
    # Offset within the current digit length
    offset = n - current_position - 1  # 0-based index
    number_index = offset // digit_length
    digit_index = offset % digit_length
    
    # The first number with the current digit length
    first_number = 10 ** (digit_length - 1)
    actual_number = first_number + number_index
    
    # Convert the number to string and get the desired digit
    return str(actual_number)[digit_index]

# Read input
n = int(input().strip())
# Find and print the digit at position n
print(find_digit_at_position(n))
```

### Explanation of the Code:
- The function `find_digit_at_position(n)` calculates which range of numbers contains the `n`-th digit.
- It iteratively increases the `digit_length` and calculates the cumulative digit count until it finds the range where `n` fits.
- It then calculates the specific number and the digit within that number.
- Finally, it reads the input, calls the function, and prints the result.

This approach is efficient and works well even for very large values of `n` up to \(10^{18}\).
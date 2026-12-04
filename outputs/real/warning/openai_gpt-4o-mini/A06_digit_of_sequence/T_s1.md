To solve the problem of finding the digit at position `n` in the sequence of concatenated positive integers, we need to consider the structure of the sequence and how the digits are distributed among the numbers.

Here's a step-by-step breakdown of the approach:

1. **Understanding the Sequence**: The sequence starts with "1", "2", "3", ..., "9", "10", "11", ..., and so on. The digits are concatenated together.

2. **Counting Digits by Number Length**:
   - Numbers with 1 digit (1 to 9): There are 9 numbers contributing 9 digits.
   - Numbers with 2 digits (10 to 99): There are 90 numbers contributing 180 digits.
   - Numbers with 3 digits (100 to 999): There are 900 numbers contributing 2700 digits.
   - And so forth.

3. **Finding the Range**:
   - We need to determine how many digits are contributed by numbers of increasing lengths until we reach or exceed `n`.
   - For each range of number lengths, we calculate the total number of digits contributed and keep a cumulative count.

4. **Locating the Exact Number**:
   - Once we find the range where `n` falls, we can calculate which specific number contains the digit at position `n`.
   - We then find the exact digit within that number.

5. **Implementation**: The following Python code implements this logic efficiently, even for large values of `n` up to \(10^{18}\).

Here's the complete Python program:

```python
def find_digit_at_position(n):
    # Step 1: Determine the length of the number that contains the nth digit
    digit_length = 1
    count_of_numbers = 9
    total_digits = 0
    
    # Step 2: Find the range where the nth digit lies
    while n > total_digits + digit_length * count_of_numbers:
        total_digits += digit_length * count_of_numbers
        digit_length += 1
        count_of_numbers *= 10  # 9, 90, 900, ...
    
    # Step 3: Find the exact number that contains the nth digit
    # Adjust n to be the index within the current digit length
    n -= total_digits
    # Find the starting number of the current digit length
    start_number = 10**(digit_length - 1)
    
    # Determine the exact number that contains the nth digit
    number_index = (n - 1) // digit_length
    digit_index = (n - 1) % digit_length
    
    actual_number = start_number + number_index
    result_digit = str(actual_number)[digit_index]
    
    return result_digit

# Read input
n = int(input().strip())
# Get the result
result = find_digit_at_position(n)
# Print the result
print(result)
```

### Explanation of the Code:
- The function `find_digit_at_position(n)` calculates which digit corresponds to the position `n`.
- It iteratively determines the range of numbers based on their digit lengths until it finds the correct range.
- It then calculates the specific number and the digit within that number that corresponds to the position `n`.
- Finally, it prints the result.

This approach is efficient and handles the upper limit of `n` (up to \(10^{18}\)) without generating the entire sequence, making it suitable for large inputs.
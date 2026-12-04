To solve the problem of finding the digit at position `n` in the endless sequence of concatenated positive integers, we can break down the task into manageable steps. The key is to efficiently determine which number contains the `n`-th digit without generating the entire sequence up to `n`.

Here's a structured approach to solve the problem:

1. **Determine the Range of Digits**: We need to figure out how many digits are contributed by numbers with different lengths:
   - 1-digit numbers (1 to 9): contribute 9 digits.
   - 2-digit numbers (10 to 99): contribute 90 * 2 = 180 digits.
   - 3-digit numbers (100 to 999): contribute 900 * 3 = 2700 digits.
   - And so on...

2. **Identify the Length of the Number**: We will keep a cumulative count of digits until we find the range that contains the `n`-th digit.

3. **Find the Exact Number**: Once we know the length of the number that contains the `n`-th digit, we can calculate the specific number and the exact digit within that number.

4. **Output the Result**: Finally, we will extract and print the digit at the specified position.

Here's the complete Python program implementing the above logic:

```python
def find_digit_at_position(n):
    # Step 1: Determine the range of digits
    digit_length = 1
    count_of_numbers = 9
    start_number = 1
    total_digits = 0
    
    # Find the range where the n-th digit lies
    while n > total_digits + digit_length * count_of_numbers:
        total_digits += digit_length * count_of_numbers
        digit_length += 1
        count_of_numbers *= 10
        start_number *= 10
    
    # Step 2: Find the exact number
    # The remaining digits to reach n
    remaining_digits = n - total_digits
    
    # Find the exact number that contains the n-th digit
    # The number's index in the current digit length
    number_index = (remaining_digits - 1) // digit_length
    digit_index = (remaining_digits - 1) % digit_length
    
    # The actual number
    actual_number = start_number + number_index
    
    # Step 3: Convert the number to string and get the required digit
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
- The function `find_digit_at_position(n)` calculates which number contains the `n`-th digit.
- It uses a loop to determine the total number of digits contributed by numbers of increasing lengths until it finds the range that includes `n`.
- It calculates the specific number and the digit within that number.
- Finally, it prints the digit found at the specified position.

This approach is efficient and works well within the constraints provided (1 ≤ n ≤ 10^6).
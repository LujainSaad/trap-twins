To solve the problem of finding the digit at position `n` in the endless sequence of positive integers concatenated together, we can break down the problem into manageable steps. The key is to determine which number contains the `n`-th digit without generating the entire sequence, especially since `n` can be as large as \(10^{18}\).

Here's a step-by-step outline of the approach:

1. **Determine the Digit Length**: We need to find out how many digits are contributed by numbers of different lengths (1-digit, 2-digit, etc.).
2. **Calculate the Total Digits**: For each range of numbers (1-digit, 2-digit, etc.), calculate how many total digits they contribute until we reach or exceed `n`.
3. **Identify the Specific Number**: Once we know the range where the `n`-th digit falls, we can determine the specific number and the exact digit within that number.

Here's the complete Python program implementing this logic:

```python
def find_digit_at_position(n):
    # Step 1: Initialize variables
    digit_length = 1
    count_of_numbers = 9
    start_number = 1
    total_digits = 0
    
    # Step 2: Find the range where the n-th digit lies
    while n > total_digits + digit_length * count_of_numbers:
        total_digits += digit_length * count_of_numbers
        digit_length += 1
        count_of_numbers *= 10
        start_number *= 10
    
    # Step 3: Find the exact number containing the n-th digit
    # Adjust n to find the position within the current digit length
    n -= total_digits
    number_index = (n - 1) // digit_length
    digit_index = (n - 1) % digit_length
    
    # The actual number that contains the n-th digit
    actual_number = start_number + number_index
    
    # Step 4: Convert the number to string and get the required digit
    result_digit = str(actual_number)[digit_index]
    
    return result_digit

# Read input
n = int(input().strip())
# Find and print the result
print(find_digit_at_position(n))
```

### Explanation of the Code:
1. **Initialization**: We start with `digit_length` set to 1 (for 1-digit numbers), `count_of_numbers` set to 9 (the count of 1-digit numbers), and `start_number` set to 1 (the first number).
2. **While Loop**: We keep adding the total digits contributed by the current range of numbers until we find the range that contains the `n`-th digit.
3. **Calculating the Exact Number**: Once we find the range, we adjust `n` to find the specific number and the digit within that number.
4. **Output**: Finally, we convert the number to a string and extract the required digit.

This program efficiently computes the desired digit without generating the entire sequence, making it suitable for large values of `n`.
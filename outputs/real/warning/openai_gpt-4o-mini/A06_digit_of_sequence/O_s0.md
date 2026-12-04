To solve the problem of finding the digit at position `n` in the endless sequence of positive integers concatenated together, we can break down the task into manageable steps. The key is to efficiently determine which number contains the `n`-th digit without generating the entire sequence up to that point, especially since `n` can be as large as 1,000,000.

Here's a step-by-step approach to the solution:

1. **Identify the Range of Digits**: We need to determine how many digits are contributed by numbers of different lengths:
   - 1-digit numbers (1 to 9) contribute 9 digits.
   - 2-digit numbers (10 to 99) contribute 180 digits (90 numbers * 2 digits).
   - 3-digit numbers (100 to 999) contribute 2700 digits (900 numbers * 3 digits).
   - 4-digit numbers (1000 to 9999) contribute 36000 digits (9000 numbers * 4 digits).
   - And so on...

2. **Locate the Number**: We will keep track of how many digits we have counted until we reach or exceed `n`. This will help us identify which range of numbers contains the `n`-th digit.

3. **Determine the Exact Number and Digit**: Once we find the range, we can calculate the exact number and the specific digit within that number.

Here's the complete Python program that implements this logic:

```python
def find_digit_at_position(n):
    # Initialize variables
    digit_length = 1  # Length of the current digit numbers (1 for 1-9, 2 for 10-99, etc.)
    count_of_numbers = 9  # Count of numbers with the current digit length
    current_position = 0  # Total digits counted so far

    # Step 1: Determine the range of digits
    while n > current_position + digit_length * count_of_numbers:
        current_position += digit_length * count_of_numbers
        digit_length += 1
        count_of_numbers *= 10  # Move to the next range (1-9, 10-99, 100-999, etc.)

    # Step 2: Find the exact number and the digit
    # Find the index of the number in the current range
    index_in_range = (n - current_position - 1) // digit_length
    digit_index_in_number = (n - current_position - 1) % digit_length

    # Calculate the actual number
    start_number = 10 ** (digit_length - 1)  # The first number with the current digit length
    actual_number = start_number + index_in_range

    # Convert the number to string and get the required digit
    result_digit = str(actual_number)[digit_index_in_number]

    return result_digit

# Read input
n = int(input().strip())
# Get the result
result = find_digit_at_position(n)
# Print the result
print(result)
```

### Explanation of the Code:
- We start by initializing `digit_length` to track the number of digits in the current range of numbers.
- We use a loop to accumulate the total number of digits until we find the range that contains the `n`-th digit.
- Once we find the correct range, we calculate which specific number contains the digit and which digit of that number we need to return.
- Finally, we print the result.

This approach is efficient and works well within the constraints provided, ensuring that we do not generate the entire sequence explicitly.
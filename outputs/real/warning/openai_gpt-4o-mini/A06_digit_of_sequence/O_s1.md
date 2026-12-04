To solve the problem of finding the digit at position `n` in the endless sequence of positive integers concatenated together, we can break down the task into manageable steps. Here's a detailed explanation of the approach we'll take, followed by the complete Python program.

### Approach:

1. **Understanding the Sequence**: The sequence starts with `1`, `2`, `3`, ..., and continues indefinitely. The digits are concatenated together, forming a long string of digits.

2. **Determine the Length of the Sequence**: We need to find out how many digits are contributed by numbers of different lengths:
   - **1-digit numbers**: From `1` to `9` (9 numbers, contributing `9` digits).
   - **2-digit numbers**: From `10` to `99` (90 numbers, contributing `180` digits).
   - **3-digit numbers**: From `100` to `999` (900 numbers, contributing `2700` digits).
   - **4-digit numbers**: From `1000` to `9999` (9000 numbers, contributing `36000` digits).
   - And so on...

3. **Finding the Range**: We will keep track of how many digits we have processed until we reach or exceed `n`. This will help us identify which range of numbers contains the `n`-th digit.

4. **Locate the Exact Number**: Once we know the range, we can calculate the exact number that contains the `n`-th digit and then find the specific digit within that number.

5. **Output the Result**: Finally, we will print the digit found at the specified position.

### Implementation:

Here is the complete Python program that implements the above logic:

```python
def find_digit_at_position(n):
    # Initialize variables
    length = 1  # Current length of numbers (1-digit, 2-digit, etc.)
    count = 9   # Count of numbers with the current length
    start = 1   # Starting number of the current length
    total_digits = 0  # Total digits counted so far

    # Find the range where the nth digit lies
    while n > total_digits + length * count:
        total_digits += length * count
        length += 1
        count *= 10
        start *= 10

    # Now we know the digit is in the range of 'length' digit numbers
    # Find the exact number
    n -= total_digits  # Adjust n to be relative to the current range
    number_index = (n - 1) // length  # Which number in this range
    digit_index = (n - 1) % length     # Which digit in that number

    # The actual number we are interested in
    actual_number = start + number_index

    # Convert to string and get the required digit
    result_digit = str(actual_number)[digit_index]
    
    return result_digit

# Read input
n = int(input().strip())

# Get the result and print it
print(find_digit_at_position(n))
```

### Explanation of the Code:

- We start by initializing the `length`, `count`, and `start` variables to track the current range of numbers.
- We use a `while` loop to determine when the cumulative count of digits exceeds `n`.
- Once we identify the correct range, we calculate which specific number contains the `n`-th digit and which digit within that number we need to extract.
- Finally, we convert the number to a string to easily access the specific digit and print it.

This program efficiently finds the desired digit without generating the entire sequence, making it suitable for large values of `n` up to `10^6`.
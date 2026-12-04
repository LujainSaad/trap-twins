To solve the problem of finding the digit at position `n` in the endless sequence of positive integers concatenated together, we need to consider the structure of the sequence and how the digits are distributed among the numbers.

Here's a step-by-step breakdown of the approach:

1. **Understanding the Sequence**: The sequence starts with "1", "2", "3", ..., "9", "10", "11", ..., and so on. The digits are not evenly distributed because single-digit numbers contribute fewer digits than two-digit numbers, and so forth.

2. **Counting Digits**: We need to determine how many digits are contributed by numbers of different lengths:
   - **1-digit numbers (1 to 9)**: There are 9 numbers contributing 9 digits.
   - **2-digit numbers (10 to 99)**: There are 90 numbers contributing 180 digits.
   - **3-digit numbers (100 to 999)**: There are 900 numbers contributing 2700 digits.
   - **4-digit numbers (1000 to 9999)**: There are 9000 numbers contributing 36000 digits.
   - And so on...

3. **Finding the Range**: We will keep track of the total number of digits contributed by each range of numbers until we find the range that contains the `n`-th digit.

4. **Locating the Exact Digit**: Once we determine the range, we can calculate the specific number and the exact digit within that number.

Here's the complete Python program implementing this logic:

```python
def find_digit_at_position(n):
    digit_length = 1
    count_of_numbers = 9
    current_position = 0
    
    # Determine the range where the nth digit lies
    while n > current_position + digit_length * count_of_numbers:
        current_position += digit_length * count_of_numbers
        digit_length += 1
        count_of_numbers *= 10  # 9, 90, 900, 9000, ...
    
    # Now we know that the nth digit is in the range of `digit_length` digits
    # Find the exact number that contains the nth digit
    # Find the offset within this range
    offset = n - current_position - 1  # zero-indexed offset
    number_index = offset // digit_length  # which number in this range
    digit_index = offset % digit_length  # which digit in that number
    
    # The first number with `digit_length` digits
    first_number = 10 ** (digit_length - 1)
    actual_number = first_number + number_index
    
    # Convert the number to string to access the specific digit
    return str(actual_number)[digit_index]

# Read input
n = int(input().strip())
# Find and print the digit at position n
print(find_digit_at_position(n))
```

### Explanation of the Code:
- The function `find_digit_at_position(n)` calculates which range of numbers contains the `n`-th digit.
- It uses a loop to accumulate the total number of digits until it surpasses `n`.
- Once the correct range is found, it calculates the specific number and the digit within that number.
- Finally, it reads the input, calls the function, and prints the result.

This approach is efficient and works within the constraints given (up to `10^18`), as it avoids generating the entire sequence explicitly.
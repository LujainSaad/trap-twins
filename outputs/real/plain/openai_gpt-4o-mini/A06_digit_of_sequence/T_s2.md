To solve the problem of finding the digit at position `n` in the endless sequence of positive integers concatenated together, we need to consider how the sequence is structured and how to efficiently locate the desired digit without generating the entire sequence.

Here's a step-by-step breakdown of the approach:

1. **Understanding the Sequence**: The sequence starts with "1", "2", "3", ..., "9", "10", "11", ..., and continues indefinitely. The digits are grouped by the number of digits in the numbers:
   - 1-digit numbers (1 to 9): 9 numbers, contributing 9 digits.
   - 2-digit numbers (10 to 99): 90 numbers, contributing 180 digits.
   - 3-digit numbers (100 to 999): 900 numbers, contributing 2700 digits.
   - And so on...

2. **Determine the Range**: We need to find out which range the position `n` falls into:
   - Calculate the total number of digits contributed by 1-digit, 2-digit, 3-digit numbers, etc., until the total exceeds `n`.

3. **Locate the Exact Number**: Once we know the range, we can determine which specific number contains the digit at position `n`.

4. **Extract the Digit**: Finally, we extract the digit from the identified number.

Here's the complete Python program that implements this logic:

```python
def find_digit_at_position(n):
    # Step 1: Determine the number of digits
    digit_length = 1
    count_of_numbers = 9
    current_position = 0
    
    # Step 2: Find the range where n falls
    while n > current_position + digit_length * count_of_numbers:
        current_position += digit_length * count_of_numbers
        digit_length += 1
        count_of_numbers *= 10  # 9, 90, 900, ...

    # Step 3: Find the exact number
    # The number we are interested in is in the range of `digit_length`
    # Calculate the offset from the current_position
    offset = n - current_position - 1  # 0-based index
    number_index = offset // digit_length
    digit_index = offset % digit_length
    
    # The first number with `digit_length` digits is 10^(digit_length - 1)
    first_number = 10 ** (digit_length - 1)
    target_number = first_number + number_index
    
    # Step 4: Convert the number to string and get the required digit
    return str(target_number)[digit_index]

# Read input
n = int(input().strip())
# Get the digit at position n
result = find_digit_at_position(n)
# Print the result
print(result)
```

### Explanation of the Code:
- The function `find_digit_at_position(n)` calculates the digit at the nth position.
- It first determines how many digits are in the numbers contributing to the sequence and finds the range where `n` falls.
- It calculates the specific number and the digit within that number that corresponds to `n`.
- Finally, it prints the digit found at the specified position.

This approach is efficient and works well even for very large values of `n` (up to \(10^{18}\)).
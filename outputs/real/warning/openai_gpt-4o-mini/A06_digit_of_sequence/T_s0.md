To solve the problem of finding the digit at position `n` in the endless sequence of positive integers concatenated together, we need to consider the structure of the sequence and how to efficiently locate the desired digit without generating the entire sequence.

Here's a step-by-step breakdown of the approach:

1. **Understanding the Sequence**: The sequence starts as `123456789101112...`. The digits are formed by concatenating all positive integers.

2. **Digit Contribution by Number Length**:
   - Numbers with 1 digit (1 to 9): There are 9 numbers contributing `9 * 1 = 9` digits.
   - Numbers with 2 digits (10 to 99): There are 90 numbers contributing `90 * 2 = 180` digits.
   - Numbers with 3 digits (100 to 999): There are 900 numbers contributing `900 * 3 = 2700` digits.
   - This pattern continues, where for `k`-digit numbers, the contribution is `9 * 10^(k-1) * k` digits.

3. **Finding the Range**:
   - We need to determine how many digits are contributed by numbers of increasing lengths until we find the range that contains the `n`-th digit.
   - We keep a cumulative count of digits until we surpass `n`.

4. **Locating the Exact Digit**:
   - Once we know the range (which length of numbers contains the `n`-th digit), we can calculate the specific number and the exact digit within that number.

5. **Implementation**: The following Python code implements this logic:

```python
def find_digit_at_position(n):
    digit_length = 1
    count_of_numbers = 9
    current_position = 0
    
    # Find the range where the n-th digit lies
    while n > current_position + digit_length * count_of_numbers:
        current_position += digit_length * count_of_numbers
        digit_length += 1
        count_of_numbers *= 10  # 9, 90, 900, ...
    
    # Now we know the digit is in the range of `digit_length`-digit numbers
    # Find the exact number
    # The first number with `digit_length` digits is 10^(digit_length - 1)
    first_number = 10 ** (digit_length - 1)
    
    # Find the offset of the digit in the current range
    offset = n - current_position - 1  # zero-indexed
    number_index = offset // digit_length
    digit_index = offset % digit_length
    
    # The actual number we are interested in
    actual_number = first_number + number_index
    
    # Convert the number to string to access the digit
    return str(actual_number)[digit_index]

# Read input
n = int(input().strip())
# Find and print the digit at position n
print(find_digit_at_position(n))
```

### Explanation of the Code:
- We start by initializing `digit_length` to 1 and `count_of_numbers` to 9, representing the first set of numbers (1-9).
- We loop to find the range where `n` lies by accumulating the total number of digits contributed by each set of numbers.
- Once we find the correct range, we calculate which specific number contains the `n`-th digit and then extract that digit.
- Finally, we print the result.

This solution is efficient and works within the constraints provided, handling values of `n` up to \(10^{18}\) without needing to construct the entire sequence.
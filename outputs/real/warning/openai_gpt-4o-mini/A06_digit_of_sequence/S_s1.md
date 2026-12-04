To solve the problem of finding the last digit on a cut piece of tape after printing house numbers sequentially, we need to consider how the numbers are concatenated and how many digits they contribute to the overall sequence.

Here's a step-by-step breakdown of the approach:

1. **Understanding the Sequence**: The sequence starts with "1", "2", "3", ..., and continues indefinitely. We need to find out how many digits are produced by these numbers until we reach or exceed `n`.

2. **Counting Digits**:
   - Single-digit numbers (1 to 9) contribute 9 digits.
   - Two-digit numbers (10 to 99) contribute 180 digits (90 numbers × 2 digits).
   - Three-digit numbers (100 to 999) contribute 2700 digits (900 numbers × 3 digits).
   - Four-digit numbers (1000 to 9999) contribute 36000 digits (9000 numbers × 4 digits).
   - We will continue this until we reach the required number of digits.

3. **Finding the Last Digit**:
   - We will keep track of how many digits we have counted and when we exceed `n`, we will determine which number contains the `n`-th digit and extract that digit.

Here is the complete Python program that implements this logic:

```python
def find_last_digit(n):
    digits_count = 0
    length = 1
    count = 9
    start = 1

    # Determine the range of numbers we are in
    while n > digits_count + length * count:
        digits_count += length * count
        length += 1
        count *= 10
        start *= 10

    # Now we know that the n-th digit is within the range of `length` digit numbers
    # Calculate the exact number that contains the n-th digit
    # Find the offset in the current range
    offset = n - digits_count - 1  # zero-indexed
    number_index = offset // length  # which number in this range
    digit_index = offset % length    # which digit in that number

    # The actual number we are interested in
    actual_number = start + number_index
    # Convert to string to access the specific digit
    return str(actual_number)[digit_index]

# Read input
n = int(input().strip())
# Output the last digit on the cut piece
print(find_last_digit(n))
```

### Explanation of the Code:
- We initialize `digits_count` to keep track of the total number of digits counted so far.
- We loop through the ranges of numbers (1-digit, 2-digit, etc.) until we find the range that contains the `n`-th digit.
- Once we find the correct range, we calculate which specific number contains the `n`-th digit and which digit of that number we need to return.
- Finally, we print the desired digit.

This program efficiently computes the result without generating the entire sequence of digits, making it suitable for the upper limit of `n` (up to 1,000,000).
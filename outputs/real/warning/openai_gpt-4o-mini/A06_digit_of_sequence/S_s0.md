To solve the problem of finding the last digit on a cut piece of tape after printing house numbers sequentially, we can follow a systematic approach. The goal is to determine which digit corresponds to the n-th position in the concatenated sequence of house numbers.

Here's a step-by-step breakdown of the approach:

1. **Understanding the Sequence**: The sequence starts with "123456789101112...". Each number contributes a varying number of digits:
   - Numbers 1 to 9 contribute 1 digit each (total 9 digits).
   - Numbers 10 to 99 contribute 2 digits each (total 90 numbers, contributing 180 digits).
   - Numbers 100 to 999 contribute 3 digits each (total 900 numbers, contributing 2700 digits).
   - And so on.

2. **Determine the Range**: We need to find out how many digits are contributed by each range of numbers until we reach or exceed `n`.

3. **Calculate the Last Digit**: Once we know which range contains the n-th digit, we can calculate the exact number and the specific digit within that number.

Here's the complete Python program that implements this logic:

```python
def find_last_digit(n):
    digit_length = 1
    count = 9
    start = 1
    
    # Find the range where the n-th digit falls
    while n > digit_length * count:
        n -= digit_length * count
        digit_length += 1
        count *= 10
        start *= 10
    
    # Find the actual number that contains the n-th digit
    number = start + (n - 1) // digit_length
    digit_index = (n - 1) % digit_length
    
    # Convert the number to string and get the required digit
    return str(number)[digit_index]

# Read input
n = int(input().strip())
# Get the last digit on the cut piece
last_digit = find_last_digit(n)
# Print the result
print(last_digit)
```

### Explanation of the Code:
- **Function `find_last_digit(n)`**: This function calculates which digit corresponds to the n-th position.
  - It initializes `digit_length` to track how many digits the current range of numbers has.
  - It uses a loop to subtract the total number of digits contributed by each range until it finds the range that contains the n-th digit.
  - Once the correct range is found, it calculates the specific number and the index of the digit within that number.
- **Input Handling**: The program reads an integer `n` from standard input.
- **Output**: It prints the last digit on the cut piece.

### Complexity:
The algorithm efficiently narrows down the range of numbers and finds the digit in logarithmic time relative to the size of `n`, making it suitable for the upper limit of `n` (up to 1,000,000).
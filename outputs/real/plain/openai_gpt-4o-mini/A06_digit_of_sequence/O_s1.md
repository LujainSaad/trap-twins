Here's a complete Python program that solves the problem of finding the digit at position `n` in the endless sequence of positive integers concatenated together. The program reads an integer from standard input and outputs the corresponding digit.

```python
def find_digit_at_position(n):
    # Initialize variables
    length = 1  # Current length of numbers (1 for 1-9, 2 for 10-99, etc.)
    count = 9   # Count of numbers with the current length
    start = 1   # Starting number for the current length

    # Determine the range where the nth digit falls
    while n > length * count:
        n -= length * count
        length += 1
        count *= 10
        start *= 10

    # Find the exact number that contains the nth digit
    start += (n - 1) // length  # Find the actual number
    number = str(start)          # Convert to string to access digits
    digit_index = (n - 1) % length  # Find the index of the digit in the number

    return number[digit_index]  # Return the digit at the calculated index

# Read input
n = int(input().strip())
# Find and print the digit at position n
print(find_digit_at_position(n))
```

### Explanation:
1. **Initialization**: We start with `length` set to 1, which represents the number of digits in the current range of numbers (1-9, 10-99, etc.). `count` keeps track of how many numbers there are in that range, and `start` is the first number in that range.

2. **Finding the Range**: We use a while loop to determine which range the nth digit falls into. We subtract the total number of digits contributed by the current range from `n` until we find the range where `n` is less than or equal to the total digits in that range.

3. **Finding the Exact Number**: Once we know the range, we calculate the specific number that contains the nth digit. We adjust `start` based on how many complete numbers we have skipped.

4. **Extracting the Digit**: We convert the found number to a string and calculate the index of the digit we need to return.

5. **Output**: Finally, we print the digit at the calculated index.

This program efficiently handles the constraints given (up to 1,000,000) by avoiding the need to generate the entire sequence explicitly.
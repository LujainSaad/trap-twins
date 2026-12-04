Here's a complete Python program that solves the problem of finding the digit at position `n` in the endless sequence of positive integers concatenated together.

```python
def find_digit_at_position(n):
    # Initialize variables to determine the range of numbers we are in
    length = 1  # Current length of numbers (1 for 1-9, 2 for 10-99, etc.)
    count = 9   # Count of numbers with the current length
    start = 1   # Starting number for the current length range

    # Determine the range where the nth digit falls
    while n > length * count:
        n -= length * count
        length += 1
        count *= 10
        start *= 10

    # Find the actual number that contains the nth digit
    # The number is found by calculating the offset from the start of this range
    number = start + (n - 1) // length
    digit_index = (n - 1) % length

    # Convert the number to string and get the specific digit
    return str(number)[digit_index]

# Read input
n = int(input().strip())

# Get the digit at position n and print it
print(find_digit_at_position(n))
```

### Explanation:
1. **Initialization**: We start with `length` set to 1 (for single-digit numbers), `count` set to 9 (the number of single-digit numbers), and `start` set to 1 (the first single-digit number).

2. **Finding the Range**: We use a loop to determine which range of numbers contains the nth digit. We subtract the total number of digits contributed by the current range from `n` until `n` is less than or equal to the number of digits in the current range.

3. **Finding the Specific Number**: Once we know the range, we calculate which specific number contains the nth digit by determining its offset from the start of that range.

4. **Extracting the Digit**: Finally, we convert the number to a string and retrieve the specific digit using the calculated index.

### Input/Output:
- The program reads an integer `n` from standard input and prints the digit at that position in the endless sequence. 

This solution efficiently handles the constraints, ensuring that it can find the digit even for large values of `n` up to 1,000,000.
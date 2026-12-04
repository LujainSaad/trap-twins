Here's a complete Python program that solves the problem of finding the digit at position `n` in the endless sequence of positive integers concatenated together. The program reads an integer from standard input and outputs the corresponding digit.

```python
def find_digit_at_position(n):
    length = 1  # Length of the numbers we are currently considering
    count = 9   # Count of numbers with the current length
    start = 1   # Starting number with the current length

    # Determine the length of the number that contains the nth digit
    while n > length * count:
        n -= length * count
        length += 1
        count *= 10
        start *= 10

    # Find the exact number that contains the nth digit
    number = start + (n - 1) // length
    digit_index = (n - 1) % length

    # Convert the number to string and get the required digit
    return str(number)[digit_index]

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    n = int(input().strip())
    print(find_digit_at_position(n))
```

### Explanation of the Code:
1. **Initialization**: We start with `length` set to 1 (for single-digit numbers), `count` set to 9 (the number of single-digit numbers), and `start` set to 1 (the first single-digit number).

2. **Finding the Length**: We enter a loop that continues until `n` is less than or equal to the total number of digits contributed by the current length of numbers. In each iteration, we subtract the total digits contributed by the current length from `n`, increment the length, and update the count and start for the next range of numbers.

3. **Finding the Exact Number**: Once we know the length of the number that contains the nth digit, we calculate which number it is by using the formula `start + (n - 1) // length`. The digit's index within that number is found using `(n - 1) % length`.

4. **Output the Digit**: Finally, we convert the number to a string and retrieve the specific digit using the calculated index.

### Usage:
To use this program, simply run it and provide an integer input (1 ≤ n ≤ 10^6). The program will output the digit at that position in the endless sequence of concatenated positive integers.
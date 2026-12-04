To solve the problem of finding the digit at position `n` in the endless sequence of concatenated positive integers, we need to consider how the sequence is constructed and how to efficiently locate the desired digit without generating the entire sequence, especially since `n` can be as large as \(10^{18}\).

Here's a step-by-step breakdown of the approach:

1. **Understanding the Sequence**: The sequence starts with "1", "2", "3", ..., "9", "10", "11", ..., and so on. The length of the numbers increases as we move to larger integers.

2. **Counting Digits**:
   - For numbers with 1 digit (1 to 9): There are 9 numbers contributing 9 digits.
   - For numbers with 2 digits (10 to 99): There are 90 numbers contributing 180 digits.
   - For numbers with 3 digits (100 to 999): There are 900 numbers contributing 2700 digits.
   - This pattern continues, where the number of digits contributed by `k`-digit numbers is given by \(9 \times 10^{(k-1)} \times k\).

3. **Finding the Range**: We need to determine how many digits are contributed by numbers with fewer digits than the digit we are looking for. This helps us identify which range the digit at position `n` falls into.

4. **Locating the Exact Digit**:
   - Once we know the range, we can calculate the exact number that contains the digit and then extract the digit from that number.

Here is the complete Python program implementing this logic:

```python
def find_digit(n):
    # Step 1: Determine the number of digits
    digit_length = 1
    count = 9
    total_digits = 0
    
    # Step 2: Find the range where the nth digit falls
    while n > total_digits + digit_length * count:
        total_digits += digit_length * count
        digit_length += 1
        count *= 10
    
    # Step 3: Find the exact number containing the nth digit
    # Adjust n to be relative to the start of the current digit length
    n -= total_digits
    
    # Determine the actual number that contains the digit
    # The first number with `digit_length` digits is 10^(digit_length - 1)
    number_index = (n - 1) // digit_length  # zero-based index
    digit_index = (n - 1) % digit_length   # zero-based index
    
    # The actual number
    start_number = 10 ** (digit_length - 1)
    actual_number = start_number + number_index
    
    # Convert the number to string and get the specific digit
    return str(actual_number)[digit_index]

# Main function to read input and output the result
if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    n = int(input().strip())
    print(find_digit(n))
```

### Explanation of the Code:
- The function `find_digit(n)` calculates which digit corresponds to the position `n`.
- It first determines how many digits are contributed by numbers of increasing digit lengths until it finds the range that contains `n`.
- It then calculates the specific number and the digit within that number that corresponds to the position `n`.
- Finally, the program reads from standard input and prints the result.

This approach is efficient and handles the upper limit of \(10^{18}\) without generating the entire sequence, making it suitable for the problem constraints.
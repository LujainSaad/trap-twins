Here's a complete Python program that solves the problem of finding the last digit on the cut piece of the house number tape after printing up to the n-th digit:

```python
def find_last_digit(n):
    current_number = 1
    digit_count = 0
    
    while True:
        # Convert the current number to string to count its digits
        current_number_str = str(current_number)
        current_length = len(current_number_str)
        
        # Check if adding this number's digits exceeds n
        if digit_count + current_length >= n:
            # Find the exact digit we need
            return current_number_str[n - digit_count - 1]
        
        # Update the digit count and move to the next number
        digit_count += current_length
        current_number += 1

# Read input
n = int(input().strip())
# Find and print the last digit
print(find_last_digit(n))
```

### Explanation:
1. **Function Definition**: The function `find_last_digit(n)` is defined to encapsulate the logic.
2. **Initialization**: We start with `current_number` set to 1 and `digit_count` initialized to 0.
3. **Loop**: We enter a loop where we convert the current number to a string to determine its length (i.e., how many digits it contributes).
4. **Check Condition**: We check if adding the current number's digits to `digit_count` would exceed `n`. If it does, we calculate the exact digit we need from the current number's string representation.
5. **Update Counts**: If we haven't reached `n`, we update `digit_count` and increment `current_number` to process the next number.
6. **Input/Output**: The program reads an integer from standard input and prints the last digit on the cut piece.

### Example:
For an input of `11`, the output will be `0`, as the sequence of digits up to the 11th digit is `12345678910`, and the 11th digit is `0`.
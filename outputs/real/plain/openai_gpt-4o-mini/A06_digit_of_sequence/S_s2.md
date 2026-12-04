Here's a complete Python program that solves the problem of finding the last digit on the cut piece of the house number tape after printing up to the n-th digit.

```python
def find_last_digit(n):
    digit_count = 0
    current_number = 1
    
    while True:
        # Convert the current number to string to count its digits
        current_number_str = str(current_number)
        current_length = len(current_number_str)
        
        # Check if adding this number's digits exceeds n
        if digit_count + current_length >= n:
            # Find the exact digit we need
            return current_number_str[n - digit_count - 1]
        
        # Otherwise, add the digits of the current number to the count
        digit_count += current_length
        current_number += 1

# Read input
n = int(input().strip())
# Find and print the last digit
print(find_last_digit(n))
```

### Explanation:
1. **Initialization**: We start with `digit_count` set to 0 and `current_number` set to 1.
2. **Loop**: We enter a loop that continues until we find the n-th digit.
   - Convert the current number to a string to determine how many digits it has.
   - Check if adding the current number's digits to `digit_count` would exceed `n`.
   - If it does exceed, we calculate the specific digit we need from the current number string.
3. **Output**: Once we find the correct digit, we return it and print it.

### Input/Output:
- The program reads an integer `n` from standard input.
- It prints the last digit on the cut piece of tape corresponding to the n-th digit. 

This solution efficiently finds the required digit without generating the entire tape, making it suitable for the upper limit of `n` (up to 1,000,000).
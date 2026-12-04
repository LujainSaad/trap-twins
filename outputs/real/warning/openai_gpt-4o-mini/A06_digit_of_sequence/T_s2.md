To solve the problem of finding the digit at position `n` in the endless sequence of positive integers concatenated together, we need to consider the structure of the sequence and how the digits are distributed across different ranges of numbers.

Here's a step-by-step breakdown of the approach:

1. **Understanding the Sequence**: The sequence starts with `1`, `2`, `3`, ..., `9`, `10`, `11`, ..., and so on. The digits from these numbers are concatenated together.

2. **Counting Digits by Ranges**:
   - **1-digit numbers (1 to 9)**: There are 9 numbers contributing `9` digits.
   - **2-digit numbers (10 to 99)**: There are `90` numbers contributing `180` digits.
   - **3-digit numbers (100 to 999)**: There are `900` numbers contributing `2700` digits.
   - **4-digit numbers (1000 to 9999)**: There are `9000` numbers contributing `36000` digits.
   - This pattern continues, where the number of digits contributed by `k`-digit numbers can be calculated as:
     \[
     \text{count} = 9 \times 10^{(k-1)} \quad \text{(for k-digit numbers)}
     \]
     \[
     \text{total digits} = \text{count} \times k
     \]

3. **Finding the Range**: We need to determine which range the position `n` falls into. We can do this by iteratively subtracting the total number of digits contributed by each range until we find the range that contains `n`.

4. **Identifying the Exact Number**: Once we know the range, we can calculate the exact number that contains the digit at position `n` and then extract that digit.

5. **Implementation**: The implementation reads the input, calculates the necessary ranges, and outputs the digit at the specified position.

Here's the complete Python program implementing this logic:

```python
def find_digit_at_position(n):
    # Initialize variables
    digit_length = 1
    count_of_numbers = 9
    start_number = 1
    
    # Determine the range where the nth digit lies
    while n > digit_length * count_of_numbers:
        n -= digit_length * count_of_numbers
        digit_length += 1
        count_of_numbers *= 10
        start_number *= 10
    
    # Find the exact number that contains the nth digit
    # The number we are interested in
    number_index = (n - 1) // digit_length
    digit_index = (n - 1) % digit_length
    
    # The actual number
    actual_number = start_number + number_index
    
    # Convert to string to access the digit
    return str(actual_number)[digit_index]

# Read input
n = int(input().strip())
# Find and print the digit at position n
print(find_digit_at_position(n))
```

### Explanation of the Code:
- The function `find_digit_at_position` calculates which range of numbers contains the `n`-th digit.
- It uses a loop to subtract the total digits contributed by each range until it finds the correct range.
- It then calculates the specific number and the digit within that number.
- Finally, it prints the digit found at the specified position.

This solution efficiently handles the constraints, even for very large values of `n` up to \(10^{18}\).
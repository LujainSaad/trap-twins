To solve the problem of finding the digit at position `n` in the endless sequence of positive integers concatenated together (i.e., "123456789101112..."), we need to consider the structure of the sequence and how to efficiently locate the desired digit without generating the entire sequence, especially since `n` can be as large as \(10^{18}\).

Here's a step-by-step breakdown of the approach:

1. **Determine the Length of Numbers**: The sequence consists of numbers with varying lengths:
   - 1-digit numbers (1 to 9): 9 numbers contribute 9 digits.
   - 2-digit numbers (10 to 99): 90 numbers contribute 180 digits.
   - 3-digit numbers (100 to 999): 900 numbers contribute 2700 digits.
   - And so forth.

2. **Calculate the Contribution of Each Length**: We can calculate how many digits are contributed by numbers of each length until we surpass `n`.

3. **Identify the Length of the Target Digit**: Once we know how many digits are contributed by numbers of lengths 1, 2, ..., k, we can determine which length contains the `n`-th digit.

4. **Locate the Exact Number**: After identifying the length, we can calculate which specific number contains the digit and then find the exact digit within that number.

5. **Output the Result**: Finally, we print the digit found.

Here's the complete Python program implementing this logic:

```python
def find_digit(n):
    length = 1
    count = 9
    start = 1
    
    # Determine the length of the number that contains the nth digit
    while n > length * count:
        n -= length * count
        length += 1
        count *= 10
        start *= 10
    
    # Find the actual number that contains the nth digit
    start += (n - 1) // length
    number_str = str(start)
    
    # Find the exact digit in that number
    digit_index = (n - 1) % length
    return number_str[digit_index]

# Read input
n = int(input().strip())
# Find and print the digit at position n
print(find_digit(n))
```

### Explanation of the Code:
- The function `find_digit(n)` computes which number contains the `n`-th digit by iterating through the lengths of numbers.
- It keeps track of how many digits have been accounted for and adjusts `n` accordingly.
- Once it finds the correct length, it calculates the specific number and retrieves the digit from that number.
- The program reads an integer from standard input, processes it, and prints the result.

This approach is efficient and works well within the constraints provided, as it avoids generating the entire sequence and instead focuses on calculating positions directly.
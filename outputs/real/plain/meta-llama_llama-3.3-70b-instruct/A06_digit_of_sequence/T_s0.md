```python
def find_digit(n):
    """
    Find the digit at position n in the endless number sequence.
    
    Args:
    n (int): The position of the digit to find (1-indexed).
    
    Returns:
    int: The digit at position n.
    """
    length = 1
    count = 9
    start = 1

    # Find the length of the numbers that the nth digit belongs to
    while n > length * count:
        n -= length * count
        length += 1
        count *= 10
        start *= 10

    # Find the number that the nth digit belongs to
    start += (n - 1) // length
    # Find the digit in the number
    s = str(start)
    return int(s[(n - 1) % length])

# Read the input
n = int(input())

# Find and print the digit
print(find_digit(n))
```
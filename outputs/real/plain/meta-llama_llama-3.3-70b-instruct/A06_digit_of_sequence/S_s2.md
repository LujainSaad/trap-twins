```python
def last_digit_on_cut_tape(n):
    """
    This function determines the last digit on the cut piece of tape.
    
    Parameters:
    n (int): The number of digits printed on the tape before it's cut.
    
    Returns:
    int: The last digit on the cut piece of tape.
    """
    length = 0
    i = 1
    while length < n:
        length += len(str(i))
        if length >= n:
            return int(str(i)[length - n - 1])
        i += 1

# Read input from standard input
n = int(input())

# Print the result to standard output
print(last_digit_on_cut_tape(n))
```
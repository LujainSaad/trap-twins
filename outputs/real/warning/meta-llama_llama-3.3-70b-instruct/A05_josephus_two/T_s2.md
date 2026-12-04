```python
def last_one_standing(n):
    """
    Returns the number of the last person standing in a circle of n people.
    
    The problem can be solved using the Josephus problem formula, which states that 
    the last person standing is the one at position (2 * (n - 2^floor(log2(n))) + 1).
    """
    import math

    # Calculate the floor of the base-2 logarithm of n
    log2_n = math.floor(math.log2(n))

    # Calculate the number of the last person standing
    last_person = 2 * (n - 2**log2_n) + 1

    return last_person

# Read the input from standard input
n = int(input())

# Print the result to standard output
print(last_one_standing(n))
```
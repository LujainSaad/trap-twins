```python
def last_one_standing(n):
    """
    This function calculates the last person standing in a circle of n people.
    
    The problem can be solved using the Josephus problem formula, which states that 
    the last person standing is the one at position (2 * (n - 2^floor(log2(n))) + 1).
    
    :param n: The number of people in the circle.
    :return: The number of the last person standing.
    """
    import math

    # Calculate the floor of the base-2 logarithm of n
    log2_n = math.floor(math.log2(n))

    # Calculate the last person standing using the Josephus problem formula
    last_person = 2 * (n - 2 ** log2_n) + 1

    return last_person

# Read the input from standard input
n = int(input())

# Calculate and print the last person standing
print(last_one_standing(n))
```
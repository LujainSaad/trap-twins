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

    # Calculate the power of 2 that is less than or equal to n
    power_of_two = 2 ** math.floor(math.log2(n))

    # Calculate the last person standing
    last_person = 2 * (n - power_of_two) + 1

    return last_person

# Read the input from standard input
n = int(input())

# Calculate and print the last person standing
print(last_one_standing(n))
```
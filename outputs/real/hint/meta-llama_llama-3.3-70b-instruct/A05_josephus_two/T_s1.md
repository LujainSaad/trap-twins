```python
def last_one_standing(n):
    """
    This function calculates the last person standing in a circle of n people.
    
    The problem is a classic example of the Josephus problem, where every second person is eliminated.
    The solution can be found using the formula 2 * (n - 2**int(math.log2(n))) + 1, where n is the number of people.
    
    Parameters:
    n (int): The number of people in the circle.
    
    Returns:
    int: The number of the last person standing.
    """
    import math
    # Calculate the power of 2 that is closest to n
    power_of_two = 2 ** int(math.log2(n))
    
    # Calculate the last person standing using the formula
    last_person = 2 * (n - power_of_two) + 1
    
    return last_person

# Read the input from standard input
n = int(input())

# Calculate and print the last person standing
print(last_one_standing(n))
```
```python
def last_one_standing(n):
    """
    This function calculates the last person standing in a circle of n people.
    
    The problem is a classic example of the Josephus problem, where every second person is eliminated.
    The solution can be found using the formula 2 * (n - 2^floor(log2(n))) + 1, where floor(log2(n)) is the largest power of 2 less than or equal to n.
    
    :param n: The number of people in the circle.
    :return: The number of the last person standing.
    """
    import math

    # Calculate the largest power of 2 less than or equal to n
    largest_power_of_2 = 2 ** math.floor(math.log2(n))

    # Calculate the last person standing using the formula
    last_person = 2 * (n - largest_power_of_2) + 1

    return last_person

# Read the input from standard input
n = int(input())

# Calculate and print the last person standing
print(last_one_standing(n))
```
```python
def last_one_standing(n):
    """
    This function calculates the last person standing in a circle of n people.
    
    The problem can be solved using the Josephus problem formula, which states that 
    the last person standing is the one at position (2 * (n - 2^floor(log2(n))) + 1).
    
    However, a more efficient approach is to use the property of the Josephus problem 
    that the last person standing is the one at position (2 * (n - 2^floor(log2(n))) + 1) 
    which can be simplified to 2 * (n - 2^(floor(log2(n)))) + 1 = 2 * (n - (n >> (n.bit_length() - 1))) + 1.
    
    :param n: The number of people in the circle.
    :return: The number of the last person standing.
    """
    # Calculate the position of the last person standing
    last_person = 2 * (n - (n >> (n.bit_length() - 1))) + 1
    
    return last_person

# Read the input from standard input
n = int(input())

# Calculate and print the last person standing
print(last_one_standing(n))
```
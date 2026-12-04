```python
def last_one_standing(n):
    """
    This function determines the last person standing in a circle of n people.
    The elimination process starts from person 1, where every second person leaves the circle.
    """
    # Initialize the list of people in the circle
    people = list(range(1, n + 1))
    
    # Initialize the index of the current person
    index = 0
    
    # Continue the elimination process until only one person is left
    while len(people) > 1:
        # Calculate the index of the person to be eliminated
        index = (index + 1) % len(people)
        
        # Remove the person at the calculated index
        people.pop(index)
        
        # Adjust the index after removal
        index -= 1
    
    # Return the last person standing
    return people[0]

# Read the input from standard input
n = int(input())

# Print the result to standard output
print(last_one_standing(n))
```

However, the above solution is not efficient for large inputs because it involves removing elements from a list, which has a time complexity of O(n). A more efficient solution can be achieved using a queue data structure or by using the mathematical property of the Josephus problem.

Here's a more efficient solution using the mathematical property:

```python
def last_one_standing(n):
    """
    This function determines the last person standing in a circle of n people.
    The elimination process starts from person 1, where every second person leaves the circle.
    """
    # The last person standing can be calculated using the formula 2 * (n - 2**int(math.log2(n))) + 1
    import math
    return 2 * (n - 2**int(math.log2(n))) + 1

# Read the input from standard input
n = int(input())

# Print the result to standard output
print(last_one_standing(n))
```

This solution has a time complexity of O(1), making it much more efficient for large inputs.
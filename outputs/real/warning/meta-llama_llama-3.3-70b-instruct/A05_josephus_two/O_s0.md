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

However, the above solution is not efficient for large inputs because it involves removing elements from a list, which has a time complexity of O(n). A more efficient solution can be achieved using the Josephus problem formula, which states that the last person standing is the one at position (2 * (n - 2^floor(log2(n))) + 1) in the circle.

Here's the optimized solution:

```python
import math

def last_one_standing(n):
    """
    This function determines the last person standing in a circle of n people.
    The elimination process starts from person 1, where every second person leaves the circle.
    """
    # Calculate the position of the last person standing using the Josephus problem formula
    position = 2 * (n - 2**math.floor(math.log2(n))) + 1
    
    # Return the last person standing
    return position

# Read the input from standard input
n = int(input())

# Print the result to standard output
print(last_one_standing(n))
```

This optimized solution has a time complexity of O(1), making it much more efficient for large inputs.
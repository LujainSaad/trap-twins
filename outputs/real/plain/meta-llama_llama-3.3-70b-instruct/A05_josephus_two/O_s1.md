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
        del people[index]
        
        # Adjust the index to point to the next person
        index -= 1
    
    # Return the last person standing
    return people[0]

# Read the input from standard input
n = int(input())

# Print the result to standard output
print(last_one_standing(n))
```
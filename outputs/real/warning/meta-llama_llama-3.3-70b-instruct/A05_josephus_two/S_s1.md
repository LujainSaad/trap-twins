```python
def last_child(n):
    """
    This function determines the last child to remain in the game of Musical Chairs.
    
    Parameters:
    n (int): The number of children in the ring.
    
    Returns:
    int: The number of the last child to remain.
    """
    # Initialize the list of children
    children = list(range(1, n + 1))
    
    # Initialize the index of the current child
    index = 0
    
    # Continue the game until only one child remains
    while len(children) > 1:
        # Calculate the index of the child to be sent home
        index = (index + 1) % len(children)
        
        # Remove the child from the list
        del children[index]
        
        # Adjust the index if necessary
        if index == len(children):
            index = 0
    
    # Return the number of the last child
    return children[0]

# Read the number of children from standard input
n = int(input())

# Determine and print the number of the last child
print(last_child(n))
```
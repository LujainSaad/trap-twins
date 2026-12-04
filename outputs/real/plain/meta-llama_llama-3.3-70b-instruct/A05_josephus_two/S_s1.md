```python
def last_child(n):
    """Returns the number of the last child remaining in the circle."""
    # Initialize the list of children
    children = list(range(1, n + 1))
    
    # Initialize the index of the current child
    index = 0
    
    # Continue until only one child remains
    while len(children) > 1:
        # Calculate the index of the child to be sent home
        index = (index + 1) % len(children)
        
        # Remove the child from the list
        del children[index]
        
        # Adjust the index to point to the next child
        index %= len(children)
    
    # Return the number of the last child
    return children[0]

# Read the number of children from standard input
n = int(input())

# Print the number of the last child
print(last_child(n))
```
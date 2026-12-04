```python
def largest_number_of_checkpoints(n, heights):
    """
    This function calculates the largest number of checkpoints a climber can choose.
    
    Parameters:
    n (int): The number of checkpoints.
    heights (list): A list of heights of each checkpoint.
    
    Returns:
    int: The largest number of checkpoints the climber can choose.
    """
    # Initialize a list to store the maximum number of checkpoints that can be chosen up to each point
    max_checkpoints = [1] * n
    
    # Iterate over each checkpoint
    for i in range(1, n):
        # For each checkpoint, compare it with all previous checkpoints
        for j in range(i):
            # If the current checkpoint is higher than the previous one, update the maximum number of checkpoints
            if heights[i] > heights[j]:
                max_checkpoints[i] = max(max_checkpoints[i], max_checkpoints[j] + 1)
    
    # Return the maximum number of checkpoints that can be chosen
    return max(max_checkpoints)

# Read the number of checkpoints
n = int(input())

# Read the heights of the checkpoints
heights = list(map(int, input().split()))

# Calculate and print the largest number of checkpoints
print(largest_number_of_checkpoints(n, heights))
```
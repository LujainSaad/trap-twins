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
    # Initialize a list to store the longest increasing subsequence ending at each position
    longest_subsequence = [1] * n
    
    # Iterate over each checkpoint
    for i in range(1, n):
        # For each previous checkpoint
        for j in range(i):
            # If the current checkpoint is higher than the previous one
            if heights[i] > heights[j]:
                # Update the longest subsequence if necessary
                longest_subsequence[i] = max(longest_subsequence[i], longest_subsequence[j] + 1)
    
    # Return the maximum length of the longest increasing subsequences
    return max(longest_subsequence)

# Read the number of checkpoints
n = int(input())

# Read the heights of the checkpoints
heights = list(map(int, input().split()))

# Calculate and print the largest number of checkpoints
print(largest_number_of_checkpoints(n, heights))
```
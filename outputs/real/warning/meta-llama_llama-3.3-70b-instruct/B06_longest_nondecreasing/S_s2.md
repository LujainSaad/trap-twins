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
    # Initialize a list to store the length of the longest increasing subsequence ending at each position
    dp = [1] * n
    
    # Initialize the maximum length of the longest increasing subsequence
    max_length = 1
    
    # Iterate over each checkpoint
    for i in range(1, n):
        # Iterate over each previous checkpoint
        for j in range(i):
            # If the current checkpoint is higher than the previous one, update the length of the longest increasing subsequence
            if heights[i] > heights[j]:
                dp[i] = max(dp[i], dp[j] + 1)
        
        # Update the maximum length of the longest increasing subsequence
        max_length = max(max_length, dp[i])
    
    # Return the maximum length of the longest increasing subsequence
    return max_length

# Read the number of checkpoints
n = int(input())

# Read the heights of each checkpoint
heights = list(map(int, input().split()))

# Calculate and print the largest number of checkpoints the climber can choose
print(largest_number_of_checkpoints(n, heights))
```
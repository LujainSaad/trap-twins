```python
def largest_number_of_checkpoints(n, heights):
    """
    This function calculates the largest number of checkpoints a climber can choose
    such that each chosen checkpoint is strictly higher than the previous chosen one.

    Args:
        n (int): The number of checkpoints.
        heights (list): A list of heights of the checkpoints.

    Returns:
        int: The largest number of checkpoints the climber can choose.
    """
    if n == 1:
        return 1

    # Initialize a list to store the longest increasing subsequence ending at each position
    lis = [1] * n

    # Initialize the maximum length of the longest increasing subsequence
    max_length = 1

    # Iterate over the list of heights
    for i in range(1, n):
        # For each height, compare it with all previous heights
        for j in range(i):
            # If the current height is greater than the previous height, update the lis
            if heights[i] > heights[j]:
                lis[i] = max(lis[i], lis[j] + 1)
        # Update the maximum length
        max_length = max(max_length, lis[i])

    return max_length


# Read the number of checkpoints
n = int(input())

# Read the heights of the checkpoints
heights = list(map(int, input().split()))

# Calculate and print the largest number of checkpoints
print(largest_number_of_checkpoints(n, heights))
```
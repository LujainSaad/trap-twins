```python
def min_stamps(n, X, stamps):
    """
    Calculate the minimum number of stamps needed to reach a total value of X.

    Args:
    n (int): The number of different stamp values.
    X (int): The total value needed.
    stamps (list): A list of stamp values.

    Returns:
    int: The minimum number of stamps needed.
    """
    # Initialize a list to store the minimum number of stamps for each value up to X
    min_stamps = [float('inf')] * (X + 1)
    min_stamps[0] = 0  # We need 0 stamps to reach a total value of 0

    # Iterate over each possible total value
    for i in range(1, X + 1):
        # Iterate over each stamp value
        for stamp in stamps:
            # If the current stamp value is less than or equal to the current total value
            if stamp <= i:
                # Update the minimum number of stamps for the current total value
                min_stamps[i] = min(min_stamps[i], min_stamps[i - stamp] + 1)

    # Return the minimum number of stamps for the total value X
    return min_stamps[X] if min_stamps[X] != float('inf') else -1


# Read input from standard input
n, X = map(int, input().split())
stamps = list(map(int, input().split()))

# Calculate and print the minimum number of stamps
print(min_stamps(n, X, stamps))
```
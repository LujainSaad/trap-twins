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

    # For each stamp value
    for stamp in stamps:
        # For each value from the stamp value up to X
        for i in range(stamp, X + 1):
            # Update the minimum number of stamps for the current value
            min_stamps[i] = min(min_stamps[i], min_stamps[i - stamp] + 1)

    # Return the minimum number of stamps for the total value X
    return min_stamps[X] if min_stamps[X] != float('inf') else -1


# Read input from standard input
n, X = map(int, input().split())
stamps = list(map(int, input().split()))

# Calculate and print the minimum number of stamps
print(min_stamps(n, X, stamps))
```
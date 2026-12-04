```python
def max_beauty(n, b):
    """
    Calculate the maximum total beauty that can be achieved by planting flowers in pots.

    Args:
    n (int): The number of pots.
    b (list): A list of beauty points for each pot.

    Returns:
    int: The maximum total beauty.
    """
    if n == 1:
        return b[0]
    elif n == 2:
        return max(b[0], b[1])
    else:
        # Initialize a list to store the maximum beauty for each pot
        max_b = [0] * n
        max_b[0] = b[0]
        max_b[1] = max(b[0], b[1])

        # Calculate the maximum beauty for each pot
        for i in range(2, n):
            # For each pot, the maximum beauty is the maximum of the beauty of the current pot plus the maximum beauty of the pot two positions before,
            # and the maximum beauty of the pot one position before
            max_b[i] = max(max_b[i-1], max_b[i-2] + b[i])

        # The maximum total beauty is the maximum beauty of the last pot
        return max_b[-1]

# Read the input
n = int(input())
b = list(map(int, input().split()))

# Calculate and print the maximum total beauty
print(max_beauty(n, b))
```
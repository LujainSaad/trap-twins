```python
def max_beauty(n, beauty):
    """
    Calculate the maximum total beauty that can be achieved by planting flowers in pots.

    Args:
    n (int): The number of pots.
    beauty (list): A list of beauty values for each pot.

    Returns:
    int: The maximum total beauty.
    """
    if n == 1:
        # If there's only one pot, the maximum beauty is the beauty of that pot.
        return beauty[0]
    elif n == 2:
        # If there are two pots, the maximum beauty is the maximum of the two pots.
        return max(beauty[0], beauty[1])
    else:
        # Initialize a list to store the maximum beauty for each subproblem.
        max_beauty_values = [0] * n
        max_beauty_values[0] = beauty[0]
        max_beauty_values[1] = max(beauty[0], beauty[1])

        # Calculate the maximum beauty for each subproblem.
        for i in range(2, n):
            # The maximum beauty for the current pot is the maximum of the following two options:
            # 1. The maximum beauty of the previous pot (i.e., don't plant a flower in the current pot).
            # 2. The beauty of the current pot plus the maximum beauty of the pot two positions before (i.e., plant a flower in the current pot).
            max_beauty_values[i] = max(max_beauty_values[i-1], max_beauty_values[i-2] + beauty[i])

        # The maximum total beauty is the last value in the max_beauty_values list.
        return max_beauty_values[-1]

# Read the input from standard input.
n = int(input())
beauty = list(map(int, input().split()))

# Calculate and print the maximum total beauty.
print(max_beauty(n, beauty))
```
```python
def max_coins(n, houses):
    """
    Calculate the maximum total number of coins that can be taken without ringing the alarm.

    Args:
    n (int): The number of houses.
    houses (list): A list of integers representing the number of coins in each house.

    Returns:
    int: The maximum total number of coins that can be taken.
    """
    if n == 1:
        # If there's only one house, return the number of coins in that house
        return houses[0]
    elif n == 2:
        # If there are two houses, return the maximum number of coins between the two houses
        return max(houses[0], houses[1])
    else:
        # Initialize a list to store the maximum total number of coins that can be taken up to each house
        max_coins_up_to_house = [0] * n
        max_coins_up_to_house[0] = houses[0]
        max_coins_up_to_house[1] = max(houses[0], houses[1])

        # For each house starting from the third house
        for i in range(2, n):
            # The maximum total number of coins that can be taken up to this house is the maximum of:
            # 1. The maximum total number of coins that can be taken up to the previous house
            # 2. The number of coins in this house plus the maximum total number of coins that can be taken up to the house two houses ago
            max_coins_up_to_house[i] = max(max_coins_up_to_house[i-1], houses[i] + max_coins_up_to_house[i-2])

        # Return the maximum total number of coins that can be taken up to the last house
        return max_coins_up_to_house[-1]

# Read the number of houses
n = int(input())

# Read the number of coins in each house
houses = list(map(int, input().split()))

# Calculate and print the maximum total number of coins that can be taken
print(max_coins(n, houses))
```
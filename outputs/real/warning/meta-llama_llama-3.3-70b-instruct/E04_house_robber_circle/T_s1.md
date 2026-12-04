```python
def max_coins(houses):
    """
    Calculate the maximum total number of coins that can be taken without ringing the alarm.

    Args:
    houses (list): A list of integers representing the number of coins in each house.

    Returns:
    int: The maximum total number of coins that can be taken.
    """
    n = len(houses)

    # Base case: If there is only one house, return the number of coins in that house.
    if n == 1:
        return houses[0]

    # Base case: If there are only two houses, return the maximum number of coins in either house.
    if n == 2:
        return max(houses[0], houses[1])

    # Calculate the maximum total number of coins that can be taken for the first n-1 houses.
    max_coins_n_1 = [0] * n
    max_coins_n_1[0] = houses[0]
    max_coins_n_1[1] = max(houses[0], houses[1])
    for i in range(2, n-1):
        max_coins_n_1[i] = max(max_coins_n_1[i-1], max_coins_n_1[i-2] + houses[i])

    # Calculate the maximum total number of coins that can be taken for the last n-1 houses.
    max_coins_n_2 = [0] * n
    max_coins_n_2[1] = houses[1]
    max_coins_n_2[2] = max(houses[1], houses[2])
    for i in range(3, n):
        max_coins_n_2[i] = max(max_coins_n_2[i-1], max_coins_n_2[i-2] + houses[i])

    # Return the maximum of the two cases.
    return max(max_coins_n_1[-2], max_coins_n_2[-1])

# Read input from standard input.
n = int(input())
houses = list(map(int, input().split()))

# Calculate and print the maximum total number of coins that can be taken.
print(max_coins(houses))
```
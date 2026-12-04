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

    # Base case: If there are only two houses, return the maximum number of coins in the two houses.
    if n == 2:
        return max(houses[0], houses[1])

    # Calculate the maximum total number of coins that can be taken for the first n-1 houses.
    dp1 = [0] * n
    dp1[0] = houses[0]
    dp1[1] = max(houses[0], houses[1])
    for i in range(2, n-1):
        dp1[i] = max(dp1[i-1], dp1[i-2] + houses[i])

    # Calculate the maximum total number of coins that can be taken for the last n-1 houses.
    dp2 = [0] * n
    dp2[1] = houses[1]
    dp2[2] = max(houses[1], houses[2])
    for i in range(3, n):
        dp2[i] = max(dp2[i-1], dp2[i-2] + houses[i])

    # Return the maximum of the two cases.
    return max(dp1[-2], dp2[-1])

# Read the number of houses and the number of coins in each house.
n = int(input())
houses = list(map(int, input().split()))

# Calculate and print the maximum total number of coins that can be taken.
print(max_coins(houses))
```
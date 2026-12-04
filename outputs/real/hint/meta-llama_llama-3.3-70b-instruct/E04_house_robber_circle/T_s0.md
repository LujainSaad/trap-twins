```python
def max_coins(houses):
    """
    This function calculates the maximum number of coins that can be taken from houses
    without ringing the alarm. The houses are arranged in a circle, so the first and last
    houses are also neighbors.

    Args:
        houses (list): A list of integers representing the number of coins in each house.

    Returns:
        int: The maximum number of coins that can be taken.
    """

    # Base case: If there are no houses, the maximum number of coins is 0.
    if not houses:
        return 0

    # Base case: If there is only one house, the maximum number of coins is the number of coins in that house.
    if len(houses) == 1:
        return houses[0]

    # Base case: If there are only two houses, the maximum number of coins is the maximum of the two houses.
    if len(houses) == 2:
        return max(houses[0], houses[1])

    # Recursive case: If there are more than two houses, we have two options:
    # 1. Take the coins from the first house and skip the second house.
    # 2. Skip the first house and take the coins from the second house.
    # We choose the option that gives us the maximum number of coins.
    def max_coins_recursive(houses, i, memo):
        if i in memo:
            return memo[i]
        if i >= len(houses):
            return 0
        if i == len(houses) - 1:
            return houses[i]
        if i == len(houses) - 2:
            return max(houses[i], houses[i + 1])
        option1 = houses[i] + max_coins_recursive(houses, i + 2, memo)
        option2 = max_coins_recursive(houses, i + 1, memo)
        memo[i] = max(option1, option2)
        return memo[i]

    # We need to consider two cases: one where we take the coins from the first house and one where we don't.
    # We choose the case that gives us the maximum number of coins.
    memo = {}
    option1 = houses[0] + max_coins_recursive(houses[2:], 0, memo)
    memo = {}
    option2 = max_coins_recursive(houses[1:], 0, memo)
    return max(option1, option2)


# Read the input
n = int(input())
houses = list(map(int, input().split()))

# Calculate and print the maximum number of coins
print(max_coins(houses))
```
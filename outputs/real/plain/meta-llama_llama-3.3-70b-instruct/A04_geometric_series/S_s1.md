```python
def calculate_coins(a, n, m):
    """
    Calculate the total number of coins in the box after n days.

    Args:
    a (int): The multiplier for the number of coins each day.
    n (int): The number of days.
    m (int): The modulo value.

    Returns:
    int: The total number of coins modulo m.
    """
    total_coins = 0
    coins_per_day = 1

    for _ in range(n):
        total_coins = (total_coins + coins_per_day) % m
        coins_per_day = (coins_per_day * a) % m

    return total_coins

def main():
    # Read input from standard input
    a, n, m = map(int, input().split())

    # Calculate and print the result
    result = calculate_coins(a, n, m)
    print(result)

if __name__ == "__main__":
    main()
```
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
    # Initialize the total number of coins to 0
    total_coins = 0
    
    # Initialize the number of coins for the current day to 1
    current_coins = 1
    
    # Iterate over each day
    for _ in range(n):
        # Add the current day's coins to the total
        total_coins = (total_coins + current_coins) % m
        
        # Update the number of coins for the next day
        current_coins = (current_coins * a) % m
    
    # Return the total number of coins modulo m
    return total_coins

def main():
    # Read the input values
    a, n, m = map(int, input().split())
    
    # Calculate and print the result
    result = calculate_coins(a, n, m)
    print(result)

if __name__ == "__main__":
    main()
```
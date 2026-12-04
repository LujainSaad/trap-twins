Here's a complete Python program that solves the problem of finding the minimum number of coins needed to pay exactly X using the given coin denominations. The program reads input from standard input and outputs the result to standard output.

```python
def min_coins(n, X, coins):
    # Initialize the count of coins
    count = 0
    
    # Start from the largest coin and work downwards
    for coin in reversed(coins):
        if X == 0:
            break
        # Use as many coins of this denomination as possible
        count += X // coin
        # Reduce X by the total value of the coins used
        X %= coin
    
    return count

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    # Read n and X
    n, X = map(int, data[0].split())
    # Read the coin denominations
    coins = list(map(int, data[1].split()))
    
    # Calculate the minimum number of coins
    result = min_coins(n, X, coins)
    
    # Print the result
    print(result)
```

### Explanation:
1. **Input Handling**: The program reads all input at once and splits it into lines. The first line contains `n` (the number of coin types) and `X` (the amount to pay). The second line contains the coin denominations.
  
2. **Coin Calculation**: The function `min_coins` calculates the minimum number of coins needed:
   - It iterates over the coin denominations in reverse order (starting from the largest).
   - For each coin, it determines how many of that coin can be used without exceeding `X` and adds that to the count.
   - It then reduces `X` by the total value of the coins used.

3. **Output**: Finally, the result (minimum number of coins) is printed.

### Example Usage:
For the input:
```
3 28
1 2 10
```
The output will be:
```
6
```
This indicates that the minimum number of coins needed to make 28 using the denominations 1, 2, and 10 is 6.
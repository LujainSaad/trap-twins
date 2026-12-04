Here's a complete Python program that solves the "Exact Change" problem as described. The program reads the number of coin values and the target amount from standard input, then calculates the minimum number of coins needed to make that amount using a greedy algorithm.

```python
def min_coins(n, X, coins):
    # Start with the total amount we need to make
    remaining_amount = X
    coin_count = 0
    
    # Iterate through the coin values in reverse order (largest to smallest)
    for coin in reversed(coins):
        if remaining_amount == 0:
            break
        # Use as many coins of this value as possible
        coin_count += remaining_amount // coin
        remaining_amount %= coin
    
    return coin_count

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    # Read n and X from the first line
    n, X = map(int, data[0].split())
    # Read the coin values from the second line
    coins = list(map(int, data[1].split()))
    
    # Calculate the minimum number of coins needed
    result = min_coins(n, X, coins)
    
    # Print the result
    print(result)
```

### Explanation:
1. **Input Handling**: The program reads all input at once and splits it into lines. The first line contains `n` (the number of coin types) and `X` (the target amount). The second line contains the coin values.
  
2. **Greedy Algorithm**: The function `min_coins` implements a greedy approach:
   - It starts with the total amount `X` and initializes a counter for the number of coins.
   - It iterates through the coin values in reverse order (from largest to smallest) to maximize the value of coins used.
   - For each coin, it calculates how many coins of that value can be used without exceeding the remaining amount and updates the remaining amount accordingly.

3. **Output**: Finally, the program prints the minimum number of coins needed to make the exact amount `X`.

### Example Usage:
If you run the program with the input:
```
3 28
1 2 10
```
It will output:
```
6
```
This indicates that the minimum number of coins needed to make 28 using the given coin values is 6.
Here's a complete Python program that solves the problem of finding the minimum number of coins needed to pay exactly X using the given coin denominations. The program reads input from standard input and outputs the result to standard output.

```python
def min_coins(n, X, coins):
    # Initialize the count of coins needed
    count = 0
    
    # Start from the largest coin and work downwards
    for coin in reversed(coins):
        if X == 0:
            break
        # Use as many of the current coin as possible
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
    
    # Get the minimum number of coins needed
    result = min_coins(n, X, coins)
    
    # Print the result
    print(result)
```

### Explanation of the Code:
1. **Function Definition**: The `min_coins` function takes the number of coin types `n`, the amount `X`, and a list of coin denominations `coins`.
2. **Coin Counting**: It initializes a counter `count` to zero. It then iterates over the coin denominations in reverse order (starting from the largest coin). For each coin, it calculates how many of that coin can be used (`X // coin`) and adds that to the count. It then updates `X` to reflect the remaining amount after using those coins (`X %= coin`).
3. **Input Handling**: The program reads all input at once, splits it into lines, and processes the first line to get `n` and `X`, and the second line to get the list of coin denominations.
4. **Output**: Finally, it prints the result, which is the minimum number of coins needed to make the exact amount `X`.

### Example Usage:
To use this program, you would typically run it in an environment where you can provide input through standard input. For example, you could save the code in a file named `exact_change.py` and run it with input redirection from a file or directly from the command line.
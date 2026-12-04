To solve the problem of finding the minimum number of coins needed to pay exactly an amount \( X \) using given coin denominations, we can utilize a greedy approach. The key insight here is that since each coin value divides the next one, we can always use the largest denomination possible at each step to minimize the number of coins used.

Here's a step-by-step breakdown of the approach:

1. **Input Reading**: Read the number of coin types \( n \) and the target amount \( X \). Then read the coin denominations.

2. **Greedy Coin Selection**: Start from the largest coin denomination and use as many of that coin as possible without exceeding \( X \). Subtract the total value of those coins from \( X \) and move to the next largest denomination.

3. **Repeat**: Continue this process until \( X \) is reduced to zero.

4. **Count Coins**: Keep a count of the total number of coins used.

The algorithm is efficient due to the constraints provided (with \( n \) being at most 10 and \( X \) being at most \( 100,000 \)). The greedy approach works perfectly here because of the divisibility property of the coin denominations.

Here is the complete Python program implementing this logic:

```python
def main():
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    # Read n and X
    n, X = map(int, data[0].split())
    
    # Read coin denominations
    coins = list(map(int, data[1].split()))
    
    # Initialize the number of coins needed
    num_coins = 0
    
    # Start from the largest coin and work downwards
    for coin in reversed(coins):
        if X == 0:
            break
        # Use as many of this coin as possible
        num_coins += X // coin
        X %= coin  # Reduce X by the total value of the coins used
    
    # Output the result
    print(num_coins)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:
- We read all input at once and split it into lines.
- The first line gives us \( n \) (number of coin types) and \( X \) (the target amount).
- The second line contains the coin denominations.
- We initialize a counter `num_coins` to keep track of how many coins we use.
- We iterate through the coin denominations in reverse (from largest to smallest).
- For each coin, we calculate how many of that coin can be used (`X // coin`) and update \( X \) accordingly.
- Finally, we print the total number of coins used.

This solution efficiently computes the minimum number of coins needed to make the exact amount \( X \) using the provided denominations.
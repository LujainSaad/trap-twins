To solve the problem of finding the minimum number of coins needed to make an exact amount \( X \) using a set of coin denominations, we can utilize a greedy algorithm. Given the constraints that each coin value divides the next one, we can always use the largest denomination possible at each step to minimize the number of coins used.

Here's a step-by-step breakdown of the approach:

1. **Input Reading**: We will read the number of coin types \( n \) and the target amount \( X \). Then, we will read the list of coin denominations.

2. **Greedy Coin Selection**: Starting from the largest coin denomination, we will determine how many of that coin can be used without exceeding \( X \). We will subtract the total value of these coins from \( X \) and move to the next largest denomination until \( X \) becomes zero.

3. **Output the Result**: Finally, we will print the total number of coins used.

Here is the complete Python program implementing the above logic:

```python
def min_coins(n, X, coins):
    count = 0
    for coin in reversed(coins):
        if X == 0:
            break
        # Use as many of this coin as possible
        count += X // coin
        X %= coin
    return count

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    # Read n and X
    n, X = map(int, data[0].split())
    # Read coin denominations
    coins = list(map(int, data[1].split()))
    
    # Calculate the minimum number of coins
    result = min_coins(n, X, coins)
    
    # Print the result
    print(result)
```

### Explanation of the Code:
- The function `min_coins` takes the number of coin types \( n \), the target amount \( X \), and the list of coin denominations.
- We iterate through the coin denominations in reverse order (from largest to smallest). For each coin, we calculate how many of that coin can be used (`X // coin`) and update the remaining amount (`X %= coin`).
- The total count of coins used is accumulated and returned.
- The main block reads input, processes it, and outputs the result.

### Complexity:
- The time complexity of this solution is \( O(n) \), where \( n \) is the number of coin denominations, which is efficient given the constraints. The space complexity is \( O(1) \) since we are using a constant amount of extra space. 

This solution is optimal for the problem constraints and effectively utilizes the properties of the coin denominations provided.
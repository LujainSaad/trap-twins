To solve this problem, we need to determine the minimum number of coins required to make an exact amount \( X \) using a given set of coin denominations. The coin denominations have two important properties: the smallest coin is always 1, and each subsequent coin is a multiple of the previous one. These properties ensure that the greedy algorithm—using the largest coins first—will always yield the optimal solution.

### Approach
1. **Problem Analysis**: The problem involves finding the minimal number of coins to sum up to a given value \( X \) using an unlimited supply of coins of specified denominations. The denominations are structured such that each coin is a multiple of the previous one, which guarantees that the greedy approach will work correctly.
2. **Intuition**: The greedy strategy involves starting with the largest denomination and using as many of these coins as possible without exceeding the remaining amount. The remaining amount is then processed with the next largest denomination, and so on, until the entire amount is accounted for.
3. **Algorithm Selection**: The algorithm processes the coins in descending order. For each coin, it calculates how many times the coin fits into the remaining amount, adds this count to the total, and updates the remaining amount to the remainder after division by the coin's value.
4. **Complexity Analysis**: The algorithm processes each coin exactly once, making it \( O(n) \) in time complexity, where \( n \) is the number of coin denominations. This is efficient given the constraints \( n \leq 10 \) and \( X \leq 10^5 \).

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    X = int(data[1])
    coins = list(map(int, data[2:2+n]))
    
    total_coins = 0
    for coin in reversed(coins):
        if X == 0:
            break
        total_coins += X // coin
        X %= coin
        
    print(total_coins)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are \( n \) (number of coin denominations) and \( X \) (target amount). The subsequent values are the coin denominations.
2. **Processing Coins**: The coins are processed in reverse order (from largest to smallest). For each coin:
   - The number of times the coin fits into the current remaining amount \( X \) is calculated using integer division.
   - This count is added to the total number of coins used.
   - The remaining amount \( X \) is updated to the remainder after dividing by the current coin's value.
3. **Termination Condition**: If at any point the remaining amount \( X \) becomes zero, the loop breaks early to avoid unnecessary iterations.
4. **Output Result**: The total number of coins used is printed, which is the minimal number required to make the exact amount \( X \).

This approach efficiently leverages the properties of the coin denominations to ensure optimality with a straightforward greedy algorithm, providing the solution in linear time relative to the number of coin denominations.
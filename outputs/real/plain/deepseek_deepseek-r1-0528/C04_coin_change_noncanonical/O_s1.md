To solve this problem, we need to determine the minimum number of coins required to make an exact payment of amount \( X \) using a given set of coin denominations. The coin denominations have the property that each coin value divides the next larger coin value, and the smallest coin is always 1. This property ensures that a greedy algorithm—using the largest coins first—will always yield the optimal solution.

### Approach
1. **Problem Analysis**: The problem involves finding the minimal number of coins to sum up to a given amount \( X \) using coins from a set where each coin is a multiple of the previous smaller coin. The key insight here is that due to the divisibility condition, the greedy approach (using the largest coins first) is optimal.
2. **Algorithm Selection**: The algorithm processes coins from the largest denomination down to the smallest. For each coin, it calculates how many of that coin can be used without exceeding the remaining amount, adds this count to the total, and updates the remaining amount by taking the modulus (remainder) after division by the current coin.
3. **Complexity Analysis**: The algorithm processes each coin exactly once, making the time complexity \( O(n) \), where \( n \) is the number of coin denominations. This is efficient given the constraints (with \( n \) up to 10 and \( X \) up to \( 10^5 \)).

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    X = int(data[1])
    coins = list(map(int, data[2:2+n]))
    
    remaining = X
    count = 0
    for i in range(n-1, -1, -1):
        if remaining == 0:
            break
        count += remaining // coins[i]
        remaining = remaining % coins[i]
    
    print(count)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are \( n \) (number of coin denominations) and \( X \) (the target amount). The subsequent values are the coin denominations.
2. **Processing Coins**: The algorithm starts with the largest coin denomination (by processing the list in reverse order). For each coin, it calculates the maximum number of that coin that can fit into the remaining amount (using integer division), adds this count to the total, and updates the remaining amount to the remainder after division.
3. **Termination**: The loop terminates early if the remaining amount becomes zero, optimizing the process. The smallest coin (1) ensures that any remaining amount can always be covered, making the solution complete.
4. **Output**: The total count of coins used is printed as the result.

This approach efficiently leverages the divisibility property of the coin denominations to minimize the number of coins used, ensuring optimal performance even for the upper constraint limits.
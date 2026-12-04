To solve this problem, we need to determine the minimum number of coins required to pay exactly a given amount \( X \) using a set of coin denominations where each coin value divides the next one (i.e., \( c_{i+1} \) is a multiple of \( c_i \)). The solution leverages the greedy algorithm, which is optimal under the given divisibility condition.

### Approach
1. **Problem Analysis**: The problem involves finding the minimal number of coins to make up an amount \( X \) using coins from a predefined set. The key insight here is that the coin system is canonical (each coin divides the next), which ensures that the greedy algorithm—using the largest coins first—will yield the optimal solution.
2. **Intuition**: By always using the largest possible coin first, we minimize the number of coins needed. This works because any remaining amount after using the largest coin can be optimally broken down using smaller coins due to the divisibility condition.
3. **Algorithm Selection**: The algorithm processes coins from the largest to the smallest. For each coin, it calculates how many times the coin can be used (via integer division) and reduces the remaining amount by the value of the coins used. The sum of these counts gives the total number of coins needed.
4. **Complexity Analysis**: The algorithm processes each coin exactly once, making it \( O(n) \), where \( n \) is the number of coin denominations. Given \( n \leq 10 \) and \( X \leq 10^5 \), this approach is efficient.

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    X = int(data[1])
    coins = list(map(int, data[2:2+n]))
    
    total_coins = 0
    rem = X
    for i in range(n-1, -1, -1):
        total_coins += rem // coins[i]
        rem = rem % coins[i]
        
    print(total_coins)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input consists of the number of coin denominations \( n \) and the target amount \( X \), followed by the list of coin denominations.
2. **Initialization**: Initialize `total_coins` to 0 to keep track of the total coins used and `rem` to \( X \) to track the remaining amount to be paid.
3. **Processing Coins**: Iterate over the coins from the largest to the smallest. For each coin:
   - Calculate how many times the coin can be used in the remaining amount using integer division.
   - Add this count to `total_coins`.
   - Update the remaining amount using the modulus operation.
4. **Output Result**: After processing all coins, print `total_coins`, which holds the minimum number of coins needed to make exactly \( X \).

This approach efficiently computes the solution by leveraging the divisibility property of the coin system, ensuring optimality with minimal computational overhead.
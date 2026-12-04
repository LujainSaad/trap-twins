To solve this problem, we need to determine the minimum number of coins required to make an exact amount \( X \) using a given set of coin denominations. The coin denominations have the property that each coin value divides the next one (i.e., \( c_{i+1} \) is a multiple of \( c_i \)), and the smallest coin is always 1. This property ensures that the greedy algorithm—using the largest coins first—will always yield the optimal solution.

### Approach
1. **Problem Analysis**: The problem involves finding the minimum number of coins to make up a given amount \( X \) using coins of specified denominations. The key observation here is that the coin system is canonical (each coin divides the next), which guarantees that the greedy approach will work. This means we can start by using the largest denomination coins as much as possible before moving to smaller denominations.
2. **Algorithm Selection**: The greedy algorithm is chosen because of the divisibility property of the coin denominations. The algorithm processes coins from the largest to the smallest. For each coin, it calculates how many of that coin can be used without exceeding the remaining amount, adds this count to the total, and reduces the remaining amount by the value of the coins used.
3. **Complexity Analysis**: The algorithm processes each coin exactly once. Given that the number of coins \( n \) is at most 10, and each operation (division and modulus) is constant time, the overall time complexity is \( O(n) \), which is efficient for the given constraints.

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    X = int(data[1])
    coins = list(map(int, data[2:2+n]))
    
    coins.reverse()
    total_coins = 0
    for coin in coins:
        total_coins += X // coin
        X %= coin
        
    print(total_coins)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are \( n \) (number of coin denominations) and \( X \) (the target amount). The next \( n \) values are the coin denominations.
2. **Processing Coins**: The list of coin denominations is reversed to process them from largest to smallest. This allows us to use the largest coins first, which is the essence of the greedy approach.
3. **Greedy Calculation**: For each coin in the reversed list:
   - The number of coins of the current denomination that can be used is calculated as \( X \) divided by the coin value (using integer division).
   - This count is added to the total number of coins.
   - The remaining amount \( X \) is updated to the remainder after dividing by the coin value.
4. **Output Result**: After processing all coins, the total number of coins used is printed. The divisibility property ensures that the remaining amount \( X \) will be reduced to zero by the end, as the smallest coin is 1.

This approach efficiently computes the minimum coins needed by leveraging the greedy algorithm, which is optimal due to the given coin system properties. The solution is both time and space efficient, handling the constraints effectively.
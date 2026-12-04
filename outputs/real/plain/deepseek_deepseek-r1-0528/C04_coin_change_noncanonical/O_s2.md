To solve this problem, we need to determine the minimum number of coins required to pay exactly an amount \( X \) using coins from a given set of denominations. The key insight here is that the coin system is canonical, meaning each coin value divides the next one (i.e., \( c_{i+1} \) is a multiple of \( c_i \)). This property allows us to use a greedy algorithm to find the optimal solution efficiently.

### Approach
1. **Problem Analysis**: The problem involves finding the minimum number of coins to make up an amount \( X \) using coins of given denominations. The denominations are provided in increasing order, and each denomination divides the next one. This divisibility condition ensures that a greedy approach—using the largest denominations first—will yield the optimal solution.
2. **Intuition**: The greedy strategy works by repeatedly using the largest coin that does not exceed the remaining amount. For each coin, we calculate how many times it can be used (which is the quotient of the remaining amount divided by the coin value) and subtract the total value of those coins from the remaining amount.
3. **Algorithm Selection**: The algorithm involves:
   - Sorting the coin denominations in descending order to prioritize larger coins.
   - Iterating through each coin denomination. For each coin, if it is less than or equal to the remaining amount, we use as many of these coins as possible.
   - Updating the remaining amount by taking the modulus with the current coin value after each step.
4. **Complexity Analysis**: Sorting the coins takes \( O(n \log n) \) time, where \( n \) is the number of coin denominations. The subsequent iteration through the coins is \( O(n) \). Since \( n \) is small (up to 10), the overall complexity is efficient and suitable for the constraints.

### Solution Code
```python
def main():
    import sys
    n, X = map(int, sys.stdin.readline().split())
    coins = list(map(int, sys.stdin.readline().split()))
    coins.sort(reverse=True)
    
    total_coins = 0
    for c in coins:
        if X >= c:
            total_coins += X // c
            X %= c
    
    print(total_coins)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The first line of input contains two integers, \( n \) (number of coin denominations) and \( X \) (the amount to pay). The second line contains the coin denominations in increasing order.
2. **Sorting Coins**: The coin denominations are sorted in descending order to facilitate the greedy approach.
3. **Greedy Coin Selection**: For each coin denomination from largest to smallest:
   - If the coin value is less than or equal to the remaining amount \( X \), the number of coins used is \( X \) divided by the coin value (using integer division).
   - The remaining amount \( X \) is updated to the remainder after division by the coin value.
4. **Output Result**: The total number of coins used is printed after processing all denominations.

This approach efficiently minimizes the number of coins by leveraging the divisibility property of the coin denominations, ensuring optimal performance even for the upper constraint limits.
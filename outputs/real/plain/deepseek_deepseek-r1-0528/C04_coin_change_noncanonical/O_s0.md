To solve this problem, we need to determine the minimum number of coins required to pay exactly a given amount \( X \) using a set of coin denominations where each coin value divides the next one (i.e., \( c_{i+1} \) is a multiple of \( c_i \)). The solution leverages the property that such coin systems are canonical, meaning the greedy algorithm—using the largest coins first—will always yield the optimal solution.

### Approach
1. **Problem Analysis**: The problem involves finding the minimum number of coins to make up an amount \( X \) using coins from a predefined set. The key observation here is that the coin system is canonical (each coin divides the next), which ensures that the greedy approach will work optimally. This means we can start by using the largest coin denomination as much as possible before moving to smaller denominations.
2. **Algorithm Selection**: The greedy algorithm is chosen because of the canonical property of the coin system. The algorithm processes coins from the largest to the smallest. For each coin, it calculates how many times the coin can be used without exceeding the remaining amount, adds this count to the total, and updates the remaining amount by taking the modulus with the current coin value.
3. **Complexity Analysis**: The algorithm processes each coin exactly once, making the time complexity \( O(n) \), where \( n \) is the number of coin denominations. Given that \( n \) is at most 10, this approach is efficient and optimal for the problem constraints.

### Solution Code
```python
def main():
    n, X = map(int, input().split())
    coins = list(map(int, input().split()))
    coins.reverse()
    total = 0
    for c in coins:
        total += X // c
        X %= c
    print(total)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The first line of input contains two integers, \( n \) (number of coin denominations) and \( X \) (the target amount). The second line contains \( n \) integers representing the coin denominations in increasing order.
2. **Processing Coins**: The list of coins is reversed to process them from largest to smallest. This allows the algorithm to use the largest denominations first, which is crucial for the greedy approach.
3. **Greedy Calculation**: For each coin in the reversed list:
   - **Division**: The number of times the current coin fits into the remaining amount \( X \) is calculated using integer division.
   - **Modulus**: The remaining amount after using the current coin is updated using the modulus operation.
   - **Total Coins**: The count of coins used is accumulated into the total.
4. **Output Result**: After processing all coins, the total count of coins used to make up \( X \) is printed.

This approach efficiently minimizes the number of coins by leveraging the canonical property of the coin system, ensuring optimal performance and correctness.
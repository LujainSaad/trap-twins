Here's a complete Python program that solves the problem of calculating the total number of coins Omar saves after `n` days, given that he multiplies the number of coins he saves each day by `a`. The result is printed modulo `m`.

```python
def main():
    import sys
    input = sys.stdin.read
    a, n, m = map(int, input().strip().split())
    
    total_coins = 0
    current_coins = 1  # On day 1, he puts 1 coin
    
    for day in range(n):
        total_coins = (total_coins + current_coins) % m
        current_coins = (current_coins * a) % m  # Update for the next day
    
    print(total_coins)

if __name__ == "__main__":
    main()
```

### Explanation:
1. **Input Reading**: The program reads a single line of input containing three integers: `a`, `n`, and `m`.
2. **Initialization**: 
   - `total_coins` is initialized to 0 to keep track of the total number of coins saved.
   - `current_coins` is initialized to 1, as Omar saves 1 coin on the first day.
3. **Loop through Days**: A loop runs for `n` days:
   - Each day, the current number of coins is added to the total, and the result is taken modulo `m` to prevent overflow.
   - The number of coins for the next day is calculated by multiplying the current number of coins by `a`, again taking modulo `m`.
4. **Output**: Finally, the total number of coins saved after `n` days is printed.

### Example:
For the input `2 4 100`, the program calculates:
- Day 1: 1 coin
- Day 2: 2 coins (1 * 2)
- Day 3: 4 coins (2 * 2)
- Day 4: 8 coins (4 * 2)

Total coins = 1 + 2 + 4 + 8 = 15, and since 15 < 100, the output is `15`.
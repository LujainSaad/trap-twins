Here's a complete Python 3 program that solves the problem of calculating the total number of coins Omar saves after `n` days, given that he saves `1` coin on the first day and `a` times as many coins on each subsequent day. The result is printed modulo `m`.

```python
def main():
    import sys
    input = sys.stdin.read
    a, n, m = map(int, input().strip().split())

    total_coins = 0
    current_coins = 1  # On day 1, he puts 1 coin

    for day in range(n):
        total_coins = (total_coins + current_coins) % m
        current_coins = (current_coins * a) % m  # Update coins for the next day

    print(total_coins)

if __name__ == "__main__":
    main()
```

### Explanation:
1. **Input Reading**: The program reads a single line of input containing three integers: `a`, `n`, and `m`.
2. **Initialization**: 
   - `total_coins` is initialized to `0` to keep track of the total number of coins saved.
   - `current_coins` is initialized to `1` since on the first day, Omar saves `1` coin.
3. **Loop through Days**: A loop runs for `n` days:
   - In each iteration, it adds the `current_coins` to `total_coins` and takes the result modulo `m`.
   - It then updates `current_coins` for the next day by multiplying it by `a` and taking modulo `m` to prevent overflow.
4. **Output**: Finally, it prints the total number of coins saved modulo `m`.

### Complexity:
- The time complexity is O(n), which is efficient given the constraints (up to 1,000,000 days).
- The space complexity is O(1) since we are using a constant amount of space regardless of the input size.
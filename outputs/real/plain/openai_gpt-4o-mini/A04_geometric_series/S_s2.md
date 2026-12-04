Here's a complete Python 3 program that solves the problem of calculating the total number of coins Omar saves after `n` days, given that he multiplies the number of coins he saves each day by `a`. The result is printed modulo `m`.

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
   - `total_coins` is initialized to 0 to keep track of the total number of coins saved.
   - `current_coins` is initialized to 1, representing the number of coins saved on the first day.
3. **Loop through Days**: A loop runs for `n` days:
   - It adds the `current_coins` to `total_coins`, taking the result modulo `m` to prevent overflow and adhere to the problem's requirements.
   - It updates `current_coins` for the next day by multiplying it by `a` and again taking modulo `m`.
4. **Output**: Finally, it prints the total number of coins saved after `n` days, modulo `m`.

### Example Usage:
If you run the program and provide the input `2 4 100`, it will output `15`, which is the correct answer for the given example.
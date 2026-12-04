```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    n = int(data[0])
    MOD = 10**9 + 7

    res = 0
    pow10 = 1
    while pow10 <= n:
        next_pow = pow10 * 10
        higher = n // next_pow
        current = (n // pow10) % 10
        lower = n % pow10

        # base for full cycles
        base = higher * 45 * pow10
        # sum of digits for digits 0..current-1 each repeated pow10 times
        second = (current * (current - 1) // 2) * pow10
        # current digit occurrences in the partial cycle
        third = current * (lower + 1)

        sum_k = (base + second + third) % MOD
        res = (res + sum_k) % MOD

        pow10 = next_pow

    print(res % MOD)

if __name__ == "__main__":
    main()
```
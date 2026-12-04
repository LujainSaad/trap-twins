```python
#!/usr/bin/env python3
import sys

MOD = 10**9 + 7

def sum_digits_upto(n):
    # sum of digits for all numbers from 0 to n inclusive
    total = 0
    p = 1
    while p <= n:
        higher = n // (10 * p)
        current = (n // p) % 10
        lower = n % p

        # contributions:
        # full cycles:
        total += higher * 45 * p
        # digits less than current in the partial cycle:
        total += (current * (current - 1) // 2) * p
        # current digit contributes (lower + 1) * current
        total += current * (lower + 1)

        p *= 10
    return total

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    n = int(data[0])
    ans = sum_digits_upto(n) % MOD
    print(ans)

if __name__ == "__main__":
    main()
```
```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    n = int(data[0])
    MOD = 10**9 + 7

    total = 0
    pow10 = 1
    while pow10 <= n:
        next_pow = pow10 * 10
        high = n // next_pow
        cur = (n // pow10) % 10
        low = n % pow10

        base = high * pow10
        # digits 1..9 (zeros contribute 0 to digit sum)
        for d in range(1, 10):
            if cur > d:
                extra = pow10
            elif cur == d:
                extra = low + 1
            else:
                extra = 0
            count = base + extra
            total = (total + (d * (count % MOD)) ) % MOD

        pow10 = next_pow

    print(total % MOD)

if __name__ == "__main__":
    main()
```
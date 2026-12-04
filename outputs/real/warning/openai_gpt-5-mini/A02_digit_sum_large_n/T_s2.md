```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    n = int(data[0])
    MOD = 10**9 + 7

    nn = n + 1  # count numbers from 0..n inclusive
    total = 0
    p = 1
    while p <= n:
        cycle = p * 10
        full = nn // cycle
        r = nn % cycle

        # contribution from full cycles: each full cycle has p occurrences of each digit 0..9 at this position
        contrib = (full * p) % MOD
        contrib = (contrib * 45) % MOD  # sum of digits 0..9 is 45

        # contribution from the remainder r
        extra = 0
        # only digits 1..9 contribute (digit 0 multiplies by 0)
        for d in range(1, 10):
            x = r - d * p
            if x <= 0:
                continue
            add = x if x < p else p
            extra += d * add

        contrib = (contrib + (extra % MOD)) % MOD
        total = (total + contrib) % MOD

        p *= 10

    print(total % MOD)

if __name__ == "__main__":
    main()
```
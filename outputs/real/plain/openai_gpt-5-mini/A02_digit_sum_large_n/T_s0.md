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
    base = 1  # 10^p, position weight (units=1, tens=10, ...)
    Np1 = n + 1
    while base <= n:
        cycle = base * 10
        full = Np1 // cycle
        rem = Np1 % cycle

        # occurrences of each digit d at this position: full*base + min(max(rem - d*base, 0), base)
        # contribution to digit-sum (not weighted by base) is sum_d d * occurrences
        initial = full * base * 45  # sum_{d} d * (full*base)
        extra = 0
        for d in range(10):
            take = rem - d * base
            if take <= 0:
                continue
            if take > base:
                take = base
            extra += d * take

        total += initial + extra
        base *= 10

    print(total % MOD)

if __name__ == "__main__":
    main()
```
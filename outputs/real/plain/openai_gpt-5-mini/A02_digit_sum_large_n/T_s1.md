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
    base = 1
    while base <= n:
        high = n // (base * 10)
        cur = (n // base) % 10
        low = n % base

        # compute contributions modulo MOD
        bmod = base % MOD
        term1 = (high % MOD) * bmod % MOD * 45 % MOD
        term2 = ((cur * (cur - 1) // 2) % MOD) * bmod % MOD
        term3 = (cur % MOD) * ((low + 1) % MOD) % MOD

        total = (total + term1 + term2 + term3) % MOD

        base *= 10

    print(total % MOD)

if __name__ == "__main__":
    main()
```
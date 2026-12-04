```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    n = int(data[0])
    MOD = 10**9 + 7

    ans = 0
    p = 1
    while p <= n:
        higher = n // (p * 10)
        cur = (n // p) % 10
        lower = n % p

        # term1: contribution from full cycles
        term1 = higher * p * 45
        # term2: digits less than cur in the partial cycle
        term2 = p * (cur * (cur - 1) // 2)
        # term3: digit equal to cur
        term3 = cur * (lower + 1)

        ans = (ans + term1 + term2 + term3) % MOD

        p *= 10

    print(ans % MOD)

if __name__ == "__main__":
    main()
```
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
    for x in range(1, n+1):
        t = x
        s = 0
        while t:
            s += t % 10
            t //= 10
        total += s
        if total >= MOD:
            total -= MOD
    print(total % MOD)

if __name__ == "__main__":
    main()
```
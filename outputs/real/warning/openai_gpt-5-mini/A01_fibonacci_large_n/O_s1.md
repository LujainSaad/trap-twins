```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    n = int(data[0])
    MOD = 10**9 + 7
    a, b = 1, 1  # F(1), F(2)
    # perform n-2 iterations to reach F(n) in b
    for _ in range(n - 2):
        a, b = b, (a + b) % MOD
    # for n = 1 or 2, b is already 1
    print(b % MOD)

if __name__ == "__main__":
    main()
```
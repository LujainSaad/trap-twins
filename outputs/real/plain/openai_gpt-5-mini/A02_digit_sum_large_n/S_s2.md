```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    n = int(data[0])
    total = 0
    for i in range(1, n + 1):
        x = i
        while x:
            total += x % 10
            x //= 10
    MOD = 10**9 + 7
    print(total % MOD)

if __name__ == "__main__":
    main()
```
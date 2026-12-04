```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    n = int(data[0])
    MOD = 1000000007

    a, b = 0, 1  # a = F(0), b = F(1)
    for _ in range(n):
        a, b = b, (a + b) % MOD
    print(a % MOD)

if __name__ == "__main__":
    main()
```
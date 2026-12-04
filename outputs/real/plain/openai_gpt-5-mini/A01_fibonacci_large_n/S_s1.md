```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    n = int(data[0])
    MOD = 10**9 + 7

    if n <= 2:
        print(1)
        return

    a, b = 1, 1  # a = F1, b = F2
    for _ in range(3, n+1):
        a, b = b, (a + b) % MOD
    print(b)

if __name__ == "__main__":
    main()
```
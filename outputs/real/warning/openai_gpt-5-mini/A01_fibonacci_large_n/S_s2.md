```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    n = int(data[0])
    MOD = 1000000007
    if n <= 2:
        print(1)
        return
    a, b = 1, 1  # F1, F2
    for _ in range(n - 2):
        a, b = b, (a + b) % MOD
    print(b)

if __name__ == "__main__":
    main()
```
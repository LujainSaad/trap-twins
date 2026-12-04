```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    n = int(data[0])
    MOD = 10**9 + 7

    digits = [0] * (n + 1)
    total = 0
    for i in range(1, n + 1):
        digits[i] = digits[i // 10] + (i % 10)
        total += digits[i]

    print(total % MOD)

if __name__ == "__main__":
    main()
```
```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    a, n, m = map(int, data[:3])
    if m == 1:
        print(0)
        return
    a %= m
    total = 0
    term = 1 % m
    for _ in range(n):
        total += term
        if total >= m:
            total -= m
        term = (term * a) % m
    print(total)

if __name__ == "__main__":
    main()
```
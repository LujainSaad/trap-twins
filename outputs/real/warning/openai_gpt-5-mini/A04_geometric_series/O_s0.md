```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    a = int(data[0]); n = int(data[1]); m = int(data[2])
    if m == 1:
        print(0)
        return
    a %= m
    s = 0
    term = 1 % m
    for _ in range(n):
        s += term
        if s >= m:
            s -= m
        term = (term * a) % m
    print(s % m)

if __name__ == "__main__":
    main()
```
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
    if a == 1:
        print(n % m)
        return
    # simple O(n) accumulation (n <= 1e6)
    s = 0
    p = 1 % m
    for _ in range(n):
        s += p
        if s >= m:
            s -= m
        p = (p * a) % m
    print(s)

if __name__ == "__main__":
    main()
```
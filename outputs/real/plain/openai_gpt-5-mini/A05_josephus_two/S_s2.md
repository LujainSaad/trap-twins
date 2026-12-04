```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    try:
        n = int(data[0])
    except:
        return
    # Josephus problem for k=2: survivor = 2*(n - 2^m) + 1 where 2^m is highest power of two <= n
    if n <= 0:
        print(0)
        return
    m = n.bit_length() - 1
    p = 1 << m
    l = n - p
    ans = 2 * l + 1
    print(ans)

if __name__ == "__main__":
    main()
```
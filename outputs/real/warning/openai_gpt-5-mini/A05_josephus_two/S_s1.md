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
    if n <= 0:
        print(0)
        return
    # Josephus problem for k=2: result = 2*(n - 2^floor(log2 n)) + 1
    highest_pow = 1 << (n.bit_length() - 1)
    l = n - highest_pow
    result = 2 * l + 1
    print(result)

if __name__ == "__main__":
    main()
```
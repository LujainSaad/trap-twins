```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    n = int(data[0])
    # highest power of two <= n
    p = 1 << (n.bit_length() - 1)
    res = 2 * (n - p) + 1
    print(res)

if __name__ == "__main__":
    main()
```
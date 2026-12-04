```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    n = int(data[0])
    if n <= 0:
        print(0)
        return
    # highest power of 2 <= n
    p = 1 << (n.bit_length() - 1)
    l = n - p
    result = 2 * l + 1
    print(result)

if __name__ == "__main__":
    main()
```
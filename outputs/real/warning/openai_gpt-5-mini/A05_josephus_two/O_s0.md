```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    n = int(data[0])
    # highest power of two <= n
    highest = 1 << (n.bit_length() - 1)
    l = n - highest
    result = 2 * l + 1
    print(result)

if __name__ == "__main__":
    main()
```
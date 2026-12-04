```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    n = int(data[0])
    # Find largest power of two <= n
    # For n >= 1, bit_length >= 1
    highest_pow = 1 << (n.bit_length() - 1)
    l = n - highest_pow
    ans = 2 * l + 1
    print(ans)

if __name__ == "__main__":
    main()
```
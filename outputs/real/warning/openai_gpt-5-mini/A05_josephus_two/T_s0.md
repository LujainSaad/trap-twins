```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    n = int(data[0])
    # n >= 1 by problem statement
    # Let n = 2^m + l, 0 <= l < 2^m. Winner = 2*l + 1
    m = n.bit_length() - 1
    pow2 = 1 << m
    l = n - pow2
    ans = 2 * l + 1
    print(ans)

if __name__ == "__main__":
    main()
```
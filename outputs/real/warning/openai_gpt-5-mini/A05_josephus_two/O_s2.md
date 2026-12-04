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
    # Find largest power of two <= n
    p = 1 << (n.bit_length() - 1)
    l = n - p
    ans = 2 * l + 1
    print(ans)

if __name__ == "__main__":
    main()
```
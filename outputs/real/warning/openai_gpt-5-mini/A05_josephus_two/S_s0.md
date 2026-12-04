```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip()
    if not data:
        return
    n = int(data.split()[0])
    # highest power of two <= n
    hp = 1 << (n.bit_length() - 1)
    l = n - hp
    ans = 2 * l + 1
    print(ans)

if __name__ == "__main__":
    main()
```
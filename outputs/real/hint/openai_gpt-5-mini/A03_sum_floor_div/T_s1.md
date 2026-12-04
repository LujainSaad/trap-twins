```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    n = int(data[0])
    res = 0
    i = 1
    while i <= n:
        q = n // i
        j = n // q
        res += q * (j - i + 1)
        i = j + 1
    print(res)

if __name__ == "__main__":
    main()
```
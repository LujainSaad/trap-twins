```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    n = int(data[0])
    ans = 0
    i = 1
    while i <= n:
        q = n // i
        last = n // q
        ans += q * (last - i + 1)
        i = last + 1
    print(ans)

if __name__ == "__main__":
    main()
```
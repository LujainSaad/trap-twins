```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    n = int(data[0])
    ans = 0
    # Sum floor(n / a) for a = 1..n
    # n is up to 1e6, a simple loop is fine
    for a in range(1, n+1):
        ans += n // a
    print(ans)

if __name__ == "__main__":
    main()
```
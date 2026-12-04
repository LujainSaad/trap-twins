```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    n = int(data[0])
    ans = 0
    k = 1
    while k <= n:
        q = n // k
        r = n // q
        ans += q * (r - k + 1)
        k = r + 1
    print(ans)

if __name__ == "__main__":
    main()
```
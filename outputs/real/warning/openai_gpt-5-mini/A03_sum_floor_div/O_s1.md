```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    n = int(data[0])
    ans = 0
    l = 1
    while l <= n:
        t = n // l
        r = n // t
        ans += t * (r - l + 1)
        l = r + 1
    print(ans)

if __name__ == "__main__":
    main()
```
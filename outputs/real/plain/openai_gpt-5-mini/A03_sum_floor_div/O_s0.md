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
        # all i in [i, j-1] have floor(n/i) == q
        j = n // q + 1
        ans += q * (j - i)
        i = j
    print(ans)

if __name__ == "__main__":
    main()
```
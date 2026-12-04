```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    n = data[0]
    a = data[1:1+n]

    prefs = [0] * (n + 1)
    for i in range(1, n+1):
        prefs[i] = prefs[i-1] ^ a[i-1]

    MASK = 0
    ans = 0
    # bits up to 29 (since ai < 2^30)
    for b in range(29, -1, -1):
        MASK |= (1 << b)
        seen = set()
        for p in prefs:
            seen.add(p & MASK)
        candidate = ans | (1 << b)
        found = False
        for p in seen:
            if (candidate ^ p) in seen:
                found = True
                break
        if found:
            ans = candidate

    print(ans)

if __name__ == "__main__":
    main()
```
```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    n = data[0]
    a = data[1:1+n]

    # build prefix xors
    prefs = [0] * (n + 1)
    for i in range(n):
        prefs[i+1] = prefs[i] ^ a[i]

    best = 0
    mask = 0
    # bits for values < 2^30 -> consider bits 29..0
    for k in range(29, -1, -1):
        mask |= (1 << k)
        seen = set()
        for x in prefs:
            seen.add(x & mask)
        candidate = best | (1 << k)
        found = False
        for v in seen:
            if (v ^ candidate) in seen:
                found = True
                break
        if found:
            best = candidate

    print(best)

if __name__ == "__main__":
    main()
```
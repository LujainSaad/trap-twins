```python
#!/usr/bin/env python3
import sys
import math

def main():
    data = sys.stdin.buffer.read().strip().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    k = int(next(it))
    freq = {}
    for _ in range(n):
        a = int(next(it))
        g = math.gcd(a, k)
        freq[g] = freq.get(g, 0) + 1

    keys = list(freq.keys())
    m = len(keys)
    ans = 0
    # count pairs (i<j)
    for i in range(m):
        d1 = keys[i]
        c1 = freq[d1]
        for j in range(i, m):
            d2 = keys[j]
            if (d1 * d2) % k == 0:
                c2 = freq[d2]
                if i == j:
                    ans += c1 * (c1 - 1) // 2
                else:
                    ans += c1 * c2
    print(ans)

if __name__ == "__main__":
    main()
```
```python
#!/usr/bin/env python3
import sys
from collections import Counter

def main():
    data = list(map(int, sys.stdin.read().strip().split()))
    if not data:
        return
    n, k = data[0], data[1]
    a = data[2:2+n]
    if k == 1:
        # all pairs sum divisible by 1
        print(n * (n - 1) // 2)
        return
    freq = Counter((x % k) for x in a)
    ans = 0
    # iterate remainders present
    for r in list(freq.keys()):
        c = (-r) % k  # same as (k - r) % k
        if r == c:
            f = freq[r]
            ans += f * (f - 1) // 2
        elif r < c:
            ans += freq[r] * freq.get(c, 0)
    print(ans)

if __name__ == "__main__":
    main()
```
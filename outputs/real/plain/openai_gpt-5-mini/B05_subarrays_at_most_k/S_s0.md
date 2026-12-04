```python
#!/usr/bin/env python3
import sys
from collections import defaultdict

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    n, K = data[0], data[1]
    a = data[2:2+n]

    freq = defaultdict(int)
    freq[0] = 1
    ps = 0
    ans = 0
    for x in a:
        ps += x
        ans += freq.get(ps - K, 0)
        freq[ps] += 1

    print(ans)

if __name__ == "__main__":
    main()
```
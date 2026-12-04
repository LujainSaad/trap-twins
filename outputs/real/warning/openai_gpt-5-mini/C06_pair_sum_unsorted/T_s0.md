```python
#!/usr/bin/env python3
import sys
from collections import defaultdict

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    n = data[0]
    K = data[1]
    arr = data[2:2+n]
    freq = defaultdict(int)
    ans = 0
    for a in arr:
        ans += freq[K - a]
        freq[a] += 1
    print(ans)

if __name__ == "__main__":
    main()
```
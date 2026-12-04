```python
#!/usr/bin/env python3
import sys
from collections import defaultdict

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    K = int(next(it))
    arr = [int(next(it)) for _ in range(n)]
    freq = defaultdict(int)
    ans = 0
    for a in arr:
        ans += freq[K - a]
        freq[a] += 1
    print(ans)

if __name__ == "__main__":
    main()
```
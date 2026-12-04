```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    K = int(next(it))
    a = [int(next(it)) for _ in range(n)]
    from collections import defaultdict
    freq = defaultdict(int)
    freq[0] = 1
    s = 0
    ans = 0
    for x in a:
        s += x
        ans += freq.get(s - K, 0)
        freq[s] += 1
    print(ans)

if __name__ == "__main__":
    main()
```
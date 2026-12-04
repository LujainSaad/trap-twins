```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    K = int(next(it))
    a = [int(next(it)) for _ in range(n)]
    from collections import defaultdict
    freq = defaultdict(int)
    pref = 0
    freq[0] = 1
    ans = 0
    for x in a:
        pref += x
        need = pref - K
        ans += freq.get(need, 0)
        freq[pref] += 1
    print(ans)

if __name__ == "__main__":
    main()
```
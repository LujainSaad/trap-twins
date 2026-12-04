```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    it = iter(data)
    n = next(it)
    K = next(it)
    a = [next(it) for _ in range(n)]
    pref = 0
    counts = {0: 1}
    res = 0
    for x in a:
        pref += x
        need = pref - K
        res += counts.get(need, 0)
        counts[pref] = counts.get(pref, 0) + 1
    print(res)

if __name__ == "__main__":
    main()
```
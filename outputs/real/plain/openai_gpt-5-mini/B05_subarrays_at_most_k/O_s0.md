```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    n, K = data[0], data[1]
    a = data[2:2+n]

    from collections import defaultdict
    pref_count = defaultdict(int)
    pref_count[0] = 1
    pref = 0
    ans = 0
    for x in a:
        pref += x
        ans += pref_count.get(pref - K, 0)
        pref_count[pref] += 1

    print(ans)

if __name__ == "__main__":
    main()
```
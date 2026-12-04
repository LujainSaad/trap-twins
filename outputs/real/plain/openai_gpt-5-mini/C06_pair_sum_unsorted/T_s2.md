```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    n = data[0]
    K = data[1]
    arr = data[2:2+n]
    counts = {}
    ans = 0
    for x in arr:
        need = K - x
        ans += counts.get(need, 0)
        counts[x] = counts.get(x, 0) + 1
    print(ans)

if __name__ == "__main__":
    main()
```
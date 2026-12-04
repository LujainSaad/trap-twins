```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    n = data[0]
    intervals = []
    idx = 1
    for _ in range(n):
        s = data[idx]; e = data[idx+1]; idx += 2
        intervals.append((e, s))  # sort by end time primarily
    intervals.sort()
    ans = 0
    last_end = -10**30
    for e, s in intervals:
        if s >= last_end:
            ans += 1
            last_end = e
    print(ans)

if __name__ == "__main__":
    main()
```
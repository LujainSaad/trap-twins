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
        intervals.append((e, s))
    intervals.sort()  # sort by end time, then by start

    count = 0
    last_end = -10**18
    for e, s in intervals:
        if s >= last_end:
            count += 1
            last_end = e

    print(count)

if __name__ == "__main__":
    main()
```
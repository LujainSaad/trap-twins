```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    intervals = []
    for _ in range(n):
        s = int(next(it)); e = int(next(it))
        intervals.append((e, s))  # store as (end, start) for easy sorting
    intervals.sort()
    count = 0
    last_end = -1 << 60  # very small
    for e, s in intervals:
        if s >= last_end:
            count += 1
            last_end = e
    print(count)

if __name__ == "__main__":
    main()
```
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
        intervals.append((s, e))
    intervals.sort(key=lambda x: (x[1], x[0]))
    count = 0
    cur_end = -1 << 60
    for s, e in intervals:
        if s >= cur_end:
            count += 1
            cur_end = e
    print(count)

if __name__ == "__main__":
    main()
```
```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    it = iter(data)
    n = next(it)
    intervals = []
    for _ in range(n):
        s = next(it); e = next(it)
        intervals.append((e, s))
    intervals.sort()  # sort by end, then by start
    cnt = 0
    last_end = -1  # since s >= 0, this is fine
    for e, s in intervals:
        if s >= last_end:
            cnt += 1
            last_end = e
    print(cnt)

if __name__ == "__main__":
    main()
```
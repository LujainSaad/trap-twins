```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    it = iter(data)
    n = next(it)
    intervals = [(next(it), next(it)) for _ in range(n)]
    intervals.sort(key=lambda x: x[1])  # sort by end time

    cnt = 0
    current_end = -1  # times are >= 0, so this is safe
    for s, e in intervals:
        if s >= current_end:
            cnt += 1
            current_end = e
    print(cnt)

if __name__ == "__main__":
    main()
```
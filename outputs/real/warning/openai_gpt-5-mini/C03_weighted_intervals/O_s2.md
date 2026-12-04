```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    n = data[0]
    arr = []
    idx = 1
    for _ in range(n):
        s = data[idx]; e = data[idx+1]; idx += 2
        arr.append((e, s))
    arr.sort()
    count = 0
    last_end = -10**20
    for e, s in arr:
        if s >= last_end:
            count += 1
            last_end = e
    print(count)

if __name__ == "__main__":
    main()
```
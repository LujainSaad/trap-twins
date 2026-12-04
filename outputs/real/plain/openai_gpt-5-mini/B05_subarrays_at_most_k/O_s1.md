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
    count = 0
    prefix = 0
    freq = {0: 1}
    for x in arr:
        prefix += x
        count += freq.get(prefix - K, 0)
        freq[prefix] = freq.get(prefix, 0) + 1
    print(count)

if __name__ == "__main__":
    main()
```
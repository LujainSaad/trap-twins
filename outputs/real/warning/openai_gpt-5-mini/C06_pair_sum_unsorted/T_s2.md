```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    n = int(data[0])
    K = int(data[1])
    arr = list(map(int, data[2:2+n]))
    freq = {}
    ans = 0
    for x in arr:
        ans += freq.get(K - x, 0)
        freq[x] = freq.get(x, 0) + 1
    print(ans)

if __name__ == "__main__":
    main()
```
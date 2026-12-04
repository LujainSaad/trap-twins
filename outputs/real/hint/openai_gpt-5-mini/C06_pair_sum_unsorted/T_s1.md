```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    n, K = data[0], data[1]
    arr = data[2:2+n]
    cnt = {}
    ans = 0
    for x in arr:
        need = K - x
        ans += cnt.get(need, 0)
        cnt[x] = cnt.get(x, 0) + 1
    print(ans)

if __name__ == "__main__":
    main()
```
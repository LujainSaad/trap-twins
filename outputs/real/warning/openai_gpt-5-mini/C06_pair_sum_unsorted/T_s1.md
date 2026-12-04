```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    K = int(next(it))
    cnt = {}
    ans = 0
    for _ in range(n):
        a = int(next(it))
        need = K - a
        ans += cnt.get(need, 0)
        cnt[a] = cnt.get(a, 0) + 1
    print(ans)

if __name__ == "__main__":
    main()
```
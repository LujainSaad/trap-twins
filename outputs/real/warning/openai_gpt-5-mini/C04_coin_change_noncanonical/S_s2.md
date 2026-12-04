```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    X = int(next(it))
    s = [int(next(it)) for _ in range(n)]
    # Greedy works because s[i] divides s[i+1]
    ans = 0
    rem = X
    for val in reversed(s):
        if rem <= 0:
            break
        cnt = rem // val
        ans += cnt
        rem -= cnt * val
    print(ans)

if __name__ == "__main__":
    main()
```
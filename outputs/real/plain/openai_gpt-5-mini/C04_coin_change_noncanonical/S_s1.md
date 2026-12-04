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
    # Greedy works because each s[i] divides s[i+1].
    cnt = 0
    rem = X
    for v in reversed(s):
        if rem <= 0:
            break
        use = rem // v
        cnt += use
        rem -= use * v
    print(cnt)

if __name__ == "__main__":
    main()
```
```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    it = iter(data)
    n = next(it)
    K = next(it)
    a = [next(it) for _ in range(n)]
    i = 0
    j = n - 1
    ans = 0
    while i < j:
        s = a[i] + a[j]
        if s == K:
            if a[i] == a[j]:
                m = j - i + 1
                ans += m * (m - 1) // 2
                break
            cntl = 1
            while i + cntl < j and a[i + cntl] == a[i]:
                cntl += 1
            cntr = 1
            while j - cntr > i and a[j - cntr] == a[j]:
                cntr += 1
            ans += cntl * cntr
            i += cntl
            j -= cntr
        elif s < K:
            i += 1
        else:
            j -= 1
    print(ans)

if __name__ == "__main__":
    main()
```
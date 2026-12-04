```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    S = int(next(it))
    a = [int(next(it)) for _ in range(n)]
    MOD = 10**9 + 7

    # Meet-in-the-middle
    n1 = n // 2
    n2 = n - n1
    left = a[:n1]
    right = a[n1:]

    from collections import Counter
    left_counts = Counter()
    for mask in range(1 << n1):
        s = 0
        # sum selected items
        for i in range(n1):
            if mask >> i & 1:
                s += left[i]
        left_counts[s] += 1

    ans = 0
    for mask in range(1 << n2):
        s = 0
        for i in range(n2):
            if mask >> i & 1:
                s += right[i]
        need = S - s
        if need in left_counts:
            ans += left_counts[need]

    print(ans % MOD)

if __name__ == "__main__":
    main()
```